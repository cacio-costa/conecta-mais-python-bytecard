from fastapi import FastAPI
import pickle, os

from modelos import Cartao

ARQUIVO_DADOS = "cartoes.pkl"


def carrega_cartoes():
    if not os.path.exists(ARQUIVO_DADOS):
        return {}
    with open(ARQUIVO_DADOS, "rb") as f:
        return pickle.load(f)
    
def salva_cartoes(cartoes: dict):
    """
    Salva o dicionário de cartões no arquivo .pkl.
    """
    with open(ARQUIVO_DADOS, "wb") as f:
        pickle.dump(cartoes, f)



app = FastAPI()

@app.get("/api/cartoes")
def listar_cartoes():
    """
    GET /api/cartoes
    - Lê o arquivo pickle
    - Converte os objetos Cartao em dicts simples
    - Retorna uma lista de cartões
    """
    
    cartoes = carrega_cartoes()
    dicionarios = [c.converte_para_dicionario() for c in cartoes.values()]

    return dicionarios


@app.post("/api/cartoes")
def criar_cartao(dados: dict):
    """
    POST /api/cartoes
    Corpo esperado (JSON):
    {
      "numero": "1234-5678-0000-0000",
      "titular": "Fulano da Silva"
    }
    """
    numero = dados["numero"]
    titular = dados["titular"]

    cartoes = carrega_cartoes()

    # simplesmente sobrescreve se já existir
    novo_cartao = Cartao(numero, titular)
    cartoes[numero] = novo_cartao

    salva_cartoes(cartoes)

    return novo_cartao.converte_para_dicionario()


@app.post("/api/cartoes/{numero}/compras")
def registrar_compra(numero: str, dados: dict):
    """
    POST /api/cartoes/{numero}/compras
    Estrutura esperada (sem validação):
    {
        "valor": 100.0,
        "data": "2024-01-10",
        "categoria": "mercado"
    }

    Comportamento:
    - Lê o arquivo
    - Busca o cartão pelo número (assume que existe)
    - Registra a compra usando o método do Cartao
    - Salva o arquivo novamente
    - Retorna a compra registrada
    """
    valor = float(dados["valor"])        # assume que existe
    data = dados["data"]          # assume que existe
    categoria = dados["categoria"]  # assume que existe

    cartoes = carrega_cartoes()

    # Assumimos que o cartão existe; se não existir, levanta KeyError (erro 500)
    cartao = cartoes[numero]
    compra = cartao.registra_compra(valor, data, categoria)

    salva_cartoes(cartoes)

    return compra.converte_para_dicionario()