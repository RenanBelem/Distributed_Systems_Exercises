import pika
import time
import os

conexao = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
canal = conexao.channel()
canal.exchange_declare(exchange='glog', exchange_type='fanout')

def publicar_mensagem(tipo, ligado, acao, comentario):
    timestamp = int(time.time())
    pid = os.getpid()
    mensagem = f"{timestamp}:{tipo}:{ligado}:{acao}:{pid}:{comentario}"
    
    canal.basic_publish(exchange='glog', routing_key='', body=mensagem)
    
    print(f"Mensagem publicada: {mensagem}")

#exemplo de mensagem de um dispositivo dev"
publicar_mensagem("DEBUG", "on", "liga", "Evento de debug de um dispositivo.")
#exemplo de mensagem para ligar/desligar a saída na tela
publicar_mensagem("verbose", "on", "liga", "Iniciando o logger.")
conexao.close()