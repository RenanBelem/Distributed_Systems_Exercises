#!/usr/bin/env python3

from sys import argv
from pika import BlockingConnection
from enum import Enum

if len(argv) < 2:
    print(f'USO: {argv[0]} <id> [<v1> <v2> ...]')  # uso correto do script
    exit(1)

idx = argv[1]  # identificador do componente
Nx = argv[2:]  # vizinhos

class Estado(Enum):
    INICIADOR = 1
    OCIOSO = 2
    VISITADO = 3
    OK = 4

estado = Estado.OCIOSO     # estado inicial
nao_visitados = []          # lista de nós não visitados
entrada = None              # nó de origem da mensagem
iniciador = False         

print("idx =", idx)
print("Nx =", Nx)

def visita(canal):
    global estado
    print(f"{idx} em não visitados: {nao_visitados}")  # exibe os nós não visitados
    if nao_visitados:
        prox = nao_visitados.pop(0)
        estado = Estado.VISITADO
        envia("Token", [prox], canal)  # envia token para o próximo nó
    else:
        estado = Estado.OK
        print(f"{idx} mudando estado para OK")  # muda estado para OK se não houver nós não visitados
        if not iniciador:
            envia("Return", [entrada], canal)  # envia retorno para o nó de origem

def recebendo(msg, origem, canal):
    global estado, nao_visitados, entrada, iniciador
    print(f"{idx} recebeu {msg} de {origem}")  # exibe mensagem recebida e origem
    if msg == "Token":
        if estado == Estado.OCIOSO:
            entrada = origem
            nao_visitados = [n for n in Nx if n != origem]
            iniciador = False
            visita(canal)  # visita o próximo nó se estiver ocioso
        elif estado == Estado.VISITADO:
            nao_visitados = [n for n in nao_visitados if n != origem]
            envia("Backedge", [origem], canal)  # envia borda de retorno se já visitado
    elif msg == "Return" or msg == "Backedge":
        visita(canal)  # visita o próximo nó se receber retorno ou borda de retorno

def envia(msg, dests, canal):
    m = idx + ":" + msg   # adiciona origem à mensagem
    for d in dests:
        print(f"{idx} enviando {msg} para {d}")  # exibe mensagem enviada e destino
        canal.basic_publish(exchange='', routing_key=d, body=m)  # envia mensagem ao destino

def espontaneamente(msg, canal):
    global estado, nao_visitados, iniciador
    print(f"{idx} é INICIADOR")  # exibe que é o iniciador
    nao_visitados = Nx[:]
    iniciador = True
    visita(canal)  # visita o próximo nó como iniciador

conexao = BlockingConnection()
canal = conexao.channel()

canal.queue_declare(queue=idx, auto_delete=True)  # declara fila para o próprio nó
for v in Nx:
    canal.queue_declare(queue=v, auto_delete=True)  # declara filas para vizinhos

def callback(canal, metodo, props, corpo):
    m = corpo.decode().split(":")
    if len(m) < 2:
        print(f"{idx} recebeu mensagem sem origem!")  # exibe se a mensagem não tiver origem
    else:
        origem = m[0]
        msg = m[1]
        if origem == "STARTER":
            espontaneamente(msg, canal)  # inicia espontaneamente
        else:
            recebendo(msg, origem, canal)  # recebe mensagem e origem

canal.basic_consume(queue=idx, on_message_callback=callback, auto_ack=True)  # configura callback
try:
    print(f"{idx} aguardando mensagens")  # exibe que está aguardando mensagens
    canal.start_consuming()  # inicia o consumo de mensagens
except KeyboardInterrupt:
    canal.stop_consuming()  # para o consumo de mensagens em caso de interrupção

conexao.close() 
