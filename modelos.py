class Cartao:

    def __init__(self, numero, titular):
        self._numero = numero
        self._titular = titular
        self._compras = []

    
    @property
    def numero(self):
        return self._numero

    
    @property
    def titular(self):
        return self._titular

    
    @property
    def compras(self):
        return self._compras
    
    
    def atualiza_informacoes(self, novo_numero, novo_titular):
        if novo_numero != '':
            self._numero = novo_numero
        
        if novo_titular != '':
            self._titular = novo_titular

    
    def registra_compra(self, valor, data, categoria):
        compra = Compra(valor, data, categoria)
        self._compras.append(compra)

        return compra

    
    def cancela_compra(self, indice):
        compra = self._compras[indice]
        compra.cancelar()

    
    def calcula_total_gasto(self):
        total = 0

        for compra in self._compras:
            if compra.status == "efetuada":
                total += compra.valor

        return total
    
    def calcula_gastos_por_categoria(self):
        total_por_categoria = {}

        for compra in self._compras:
            if compra.status == "efetuada":
                categoria = compra.categoria

                if categoria not in total_por_categoria:
                    total_por_categoria[categoria] = 0

                total_por_categoria[categoria] += compra.valor

        return total_por_categoria
    

    def converte_para_dicionario(self):
        return {
            "numero": self.numero,
            "titular": self.titular,
            "total_gasto": self.calcula_total_gasto(),
            "gastos_por_categoria": self.calcula_gastos_por_categoria(),
            "compras": [compra.converte_para_dicionario() for compra in self.compras]
        }
    

    def __str__(self):
        return f'Número: {self.numero}, Titular: {self.titular}'
        


class Compra:

    def __init__(self, valor, data, categoria, status = "efetuada"):
        self._valor = valor
        self._data = data
        self._categoria = categoria
        self._status = status

    
    @property
    def valor(self):
        return self._valor

    
    @property
    def data(self):
        return self._data
    

    @property
    def categoria(self):
        return self._categoria
    
    @property
    def status(self):
        return self._status
    
    
    def cancelar(self):
        self._status = "cancelada"

    
    def converte_para_dicionario(self):
        return {
            "valor": self.valor,
            "data": self.data,
            "categoria": self.categoria,
            "status": self.status
        }


    def __str__(self):
        return f'Valor: R$ {self.valor:.2f}, Data: {self.data}, Categoria: {self.categoria}, Status: {self.status}'
    
    
