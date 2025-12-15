from flask import Flask, request, jsonify
from flask_restful import Api, Resource

app = Flask(__name__)
api = Api(app)

class BankAccount(Resource):
    def __init__(self):
        self.balance = 0.0

    def get(self):
        return {"saldo": self.balance}

    def put(self, amount):
        self.balance += amount
        return {"saldo": self.balance}

    def delete(self, amount):
        amount = float(amount)
        if self.balance < amount:
            return {"error": "Saldo insuficiente"}, 400
        self.balance -= amount
        return {"saldo": self.balance}

api.add_resource(BankAccount, "/contas/1234-5", "/contas/1234-5/deposito/<float:amount>", "/contas/1234-5/saque/<float:amount>")

if __name__ == "__main__":
    app.run(port=1313)
