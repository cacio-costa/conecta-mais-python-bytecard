class Cartao:

    def __init__(self, numero, titular):
        self._numero = numero
        self._titular = titular
        self._compras = []



class Compra:

    def __init__(self, valor, data, categoria):
        self._valor = valor
        self._data = data
        self._categoria = categoria