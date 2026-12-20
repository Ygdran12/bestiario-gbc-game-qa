# Bestiário GBC — Automação de Game QA e Testes de API 
Este repositório contém uma suíte automatizada de testes de API em Python focada em Game QA (Quality Assurance para Jogos de RPG). O objetivo é validar o contrato HTTP e as regras de negócio de balanceamento dos atributos de monstros antes que os dados entrem em produção.
![Bestiário GBC — Starter Team](bestiario\_gbc\_showcase.gif)

--- 

Regras de Negócio Validada

O script de testes consome um endpoint REST (JSON) contendo a lista de criaturas e executa as seguintes verificações:
1. Validação de Contrato HTTP: Confirma se o servidor responde com 200 OK.
2. Sanidade de HP: Garante que monstros ativos não possuem HP zerado ou negativo (HP > 0).
3. Balanceamento de Atributos: Impede que monstros da zona inicial excedam o teto de poder de ataque (Ataque <= 100).
4. Integridade de Campos Obrigatórios: Verifica se o \`tipo\` do elemento e o arquivo de \`sprite\` estão preenchidos.

---

Tecnologias Utilizadas

* **Python 3**
* **Requests** (para chamadas HTTP)
* **npoint.io** (para simulação de API JSON na nuvem)

---

Exemplo de Execução do Relatório de Testes
```text
Conectando a API do Bestiário GBC...

Status HTTP da API: 200
Total de monstros no banco de dados: 4

INICIANDO BATERIA DE TESTES DE BALANCEAMENTO (GAME QA)...

TESTE DE CONTRATO HTTP: PASSED (200 OK)

FAILED: [Buggy\_Goblins] | Falhas de QA: HP inválido (-15), Ataque desbalanceado (250), Atributos essenciais ausentes (tipo ou sprite vazio) 

BATERIA DE TESTES DE GAME QA FINALIZADA!
