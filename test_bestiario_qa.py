import requests

# URL gerada no npoint.io
url_api = "https://api.npoint.io/d3776e1aef2ac91a600a"

print("Conectando a API do Bestiário GBC...\n")

# Dispara a requisição HTTP
resposta = requests.get(url_api)
status_code = resposta.status_code
monstros = resposta.json()

print(f"Status HTTP da API: {status_code}")
print(f"Total de monstros no banco de dados: {len(monstros)}\n")

print("INICIANDO BATERIA DE TESTES DE BALANCEAMENTO (GAME QA)...\n")

# Teste 1: Validação do Contrato HTTP (Esperado 200 OK)
if status_code == 200:
  print("TESTE DE CONTRATO HTTP: PASSED (200 OK)\n")
else:
  print(f"TESTE DE CONTRATO HTTP: FAILED ({status_code})\n")

# Teste 2: Bateria de Regras de Negócio de Game Balance
for monstro in monstros:
  nome = monstro["nome"]
  hp = monstro["hp"]
  atk = monstro["atk"]
  tipo = monstro["tipo"]
  sprite = monstro["sprite"]
  status = monstro["status"]

  erros = []

# Regra A: Monstro ativo precisa ter HP > 0
if status == "ativo" and hp <= 0:
  erros.append(f"HP inválido ({hp})")

# Regra B: Ataque não pode ser superior a 100 na 1º área
if atk > 100:
  erros.append(f"Ataque desbalanceado ({atk})")

# Regra C: Tipo e Sprite são obrigatórios
if tipo == "" or sprite == "":
  erros.append("Atributos essenciais ausentes (tipo ou sprite vazios)")

# Diagnóstico Final do Monstro
if len(erros) == 0:
  print(f"PASSED: [{nome}] | HP: {hp} | Atk: {atk} | Tipo: {tipo}")
else:
  motivos = ",".join(erros)
  print(f"FAILED: [{nome}] | Falhas de QA: {motivos}")

print("\n BATERIA DE TESTES DE GAME QA FINALIZADA!") 
