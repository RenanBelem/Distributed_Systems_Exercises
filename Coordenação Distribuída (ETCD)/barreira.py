import time
import etcd3
from sys import argv

total_tarefas = "nr_total_tarefas"
barreira = "barreira_distribuida"

def transforma_int(cliente, chave) -> int:
    resultado = cliente.get(chave)[0]
    return int(resultado.decode('utf-8')) if resultado else 0

def insere_valor_etcd(cliente, chave, valor):
    cliente.put(chave, str(valor))

def run():
    cliente = etcd3.client()
    trava = cliente.lock(barreira, ttl=60)
    trava.acquire(None)

    tarefas = int(argv[1]) if len(argv) > 1 else transforma_int(cliente, total_tarefas)
    if not transforma_int(cliente, total_tarefas):
        insere_valor_etcd(cliente, total_tarefas, tarefas)

    trava.release()

    for i in range(1, 11):
        print(i)
        time.sleep(1)

    print("Chegou na barreira...")
    trava.acquire(None)

    tarefas = transforma_int(cliente, total_tarefas)
    if tarefas > 0:
        insere_valor_etcd(cliente, total_tarefas, tarefas - 1)

    trava.release()

    while tarefas > 0:
        tarefas = transforma_int(cliente, total_tarefas)

    print("Passou a barreira")
    trava.refresh()

    print("Fim")

if __name__ == "__main__":
    run()
