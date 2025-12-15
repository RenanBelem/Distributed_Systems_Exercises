import Pyro5.api
import threading
import math
from collections import Counter

@Pyro5.api.expose
class Voter:
    def __init__(self, ve, to):
        self.ve = ve  # número de mensagens esperadas
        self.to = to  # timeout em segundos
        self.messages = []
        self.lock = threading.Lock()
        self.timer = None

    # Inicia o timer para o timeout
    def start_timer(self):
        self.timer = threading.Timer(self.to, self.handle_timeout)
        self.timer.start()

    # Função chamada quando o timeout é atingido
    def handle_timeout(self):
        with self.lock:
            self.produce_verdict(timeout_triggered=True)

    # Envia uma mensagem para o voter
    def send(self, msg):
        with self.lock:
            self.messages.append(msg)
            if len(self.messages) == 1:
                self.start_timer()
            if len(self.messages) == self.ve:
                if self.timer:
                    self.timer.cancel()  # cancela o timeout
                self.produce_verdict()

    # Produz o veredito final
    def produce_verdict(self, timeout_triggered=False):
        if timeout_triggered and not self.messages:
            print("Veredito: Inconclusivo (nenhuma mensagem recebida)")
            return

        # Conta a quantidade de mensagens iguais
        count = Counter(self.messages)
        majority_count = math.ceil((len(self.messages) + 1) / 2)
        for msg, cnt in count.items():
            if cnt >= majority_count:
                print(f"Veredito: {msg}")
                return
        print("Veredito: Inconclusivo (não houve maioria)")

if __name__ == "__main__":
    voter = Voter(ve=5, to=10)  
    daemon = Pyro5.server.Daemon()
    ns = Pyro5.api.locate_ns()
    uri = daemon.register(voter)
    ns.register("Voter", uri)
    print(f"URI do voter: {uri}")
    daemon.requestLoop()
