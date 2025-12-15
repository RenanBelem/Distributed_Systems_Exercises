#!/usr/bin/env python3
from flask import Flask, request, jsonify
from flask_restful import Api, Resource

app = Flask(__name__)
api = Api(app)

class Conta(Resource):
    def __init__(self):
        self.saldo = 0.0

    def get(self):
        return {"saldo": self.saldo}

    def deposito(self, valor):
        self.saldo += valor
        return {"saldo": self.saldo}

    def saque(self, valor):
        valor = float(valor)
        if self.saldo < valor:
            return {"error": "Saldo insuficiente"}, 400
        self.saldo -= valor
        return {"saldo": self.saldo}

    def post(self):
        data = request.json
        if "op" not in data or "valor" not in data:
            return {"error": "Operação ou valor não fornecido"}, 400
        operacao = data["op"]
        valor = data["valor"]
        if operacao == "deposito":
            return self.deposito(valor)
        elif operacao == "saque":
            return self.saque(valor)
        else:
            return {"error": "Operação inválida"}, 400

    def patch(self):
        return self.post()

api.add_resource(Conta, "/contas/1234-5", "/contas/1234-5/deposito", "/contas/1234-5/saque")

if __name__ == "__main__":
    app.run(port=1313)
