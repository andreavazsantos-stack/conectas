import requests

cep = input ("CEP (só números): ")
url = f"https://viacep.com.br/ws/{cep}/json/"
respostas = requests.get(url, timeout=10)
dados = respostas.json()
print(dados["logradouro"], "-", dados["uf"])
