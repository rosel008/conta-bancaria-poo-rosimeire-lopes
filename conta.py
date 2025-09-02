# atividade conta bancaria poo 01/09

class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def exibir_saldo(self):
            print(f"ola, meu nome é {self.titular} e meu saldo é {self.saldo} reis na conta")

pessoa1 = ContaBancaria("dayson", 10)
pessoa2 = ContaBancaria("rose", 8000)
pessoa3 = ContaBancaria("roselina", 160)

pessoa1.exibir_saldo()
pessoa2.exibir_saldo()
pessoa3.exibir_saldo()
