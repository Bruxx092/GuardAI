# 🛡️ GuardAI — Agente de Cibersegurança no Hermes

> Especialização defensiva em **Análise de Vulnerabilidades e AppSec** construída sobre o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para rodar no **Hermes Agent** (e em qualquer harness compatível com `AGENTS.md`).

O **GuardAI** demonstra como especializar um agente de IA sem treinar nenhum modelo: todo o comportamento defensivo, o método de análise de risco e o conhecimento de cibersegurança vivem em arquivos Markdown versionados no repositório.

Em vez de responder direto com comandos prontos, o GuardAI **entende o contexto primeiro**, classifica **Impacto, Probabilidade e Severidade** em um formato padronizado (ligado à **tríade CID** e ao **MITRE ATT&CK**) e orienta a correção e a validação passo a passo.

---

## 🎯 O que foi criado neste desafio

| Componente | Arquivo | Papel no agente |
|---|---|---|
| **Skill de Análise de Vulnerabilidades** | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Roteiro defensivo passo a passo: coleta de contexto obrigatória, análise conceitual, mapeamento MITRE ATT&CK e relatório padronizado de risco |
| **Guia humano da Skill** | [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Explica a skill, regras defensivas e exemplos de prompts para estudantes e revisores |
| **Base de Conhecimento de Segurança** | [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Conceitos de vulnerabilidade, ameaça, risco, tríade CID, matriz padronizada de severidade (Impacto × Probabilidade), CWE/OWASP/MITRE ATT&CK e boas práticas |
| **Persona especializada** | [`agent/persona.md`](agent/persona.md) | Acrescenta a postura defensiva e baseada em risco do GuardAI ao mentor da DIO |
| **Registro no agente** | [`AGENTS.md`](AGENTS.md) | Registra o conhecimento de segurança, a linha da skill `vulnerability-analysis` na tabela e as regras defensivas |
| **Laboratório prático de AppSec (SQLi)** | [`lab/`](lab/README.md) | Código didático vulnerável ([`lab/app_vulnerable.py`](lab/app_vulnerable.py)), versão corrigida parametrizada ([`lab/app.py`](lab/app.py)) e teste automatizado ([`lab/test_sqli_mitigation.py`](lab/test_sqli_mitigation.py)) |

### ✨ Melhoria implementada (evolução do desafio)
- **Relatório padronizado de risco**: toda análise segue a mesma estrutura comparável (**Impacto × Probabilidade → Severidade final** pela matriz em `agent/knowledge/security-basics.md`, impacto na **tríade CID** e mapeamento **MITRE ATT&CK**).
- **Laboratório verificável de AppSec**: demonstra na prática o ciclo completo *vulnerável → análise AppSec → correção parametrizada → re-varredura e teste automatizado*.

---

## 🚀 Como executar no Hermes

### 1️⃣ Instale o Hermes Agent

- **Windows (PowerShell nativo):**
  ```powershell
  iex (irm https://hermes-agent.nousresearch.com/install.ps1)
  ```
- **Linux / macOS / WSL2:**
  ```bash
  curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
  ```

Após instalar, abra um novo terminal e configure seu provedor/modelo com:

```bash
hermes setup
```

### 2️⃣ Clone o GuardAI e abra o Hermes **dentro da pasta do projeto**

```bash
git clone https://github.com/Bruxx092/GuardAI.git
cd GuardAI
hermes
```

> ⚠️ **Cuidado importante:** execute o comando `hermes` sempre em um terminal aberto **na raiz da pasta `GuardAI`** (onde está o `AGENTS.md`). Se abrir em outro diretório, o Hermes não encontrará os arquivos `AGENTS.md`, `agent/` e `skills/` deste projeto.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|---|---|---|
| [**Análise de vulnerabilidades**](skills/vulnerability-analysis/SKILL.md) | Analisa código, servidores e configurações com coleta de contexto, matriz de risco padronizada, MITRE ATT&CK e correção defensiva | *"Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo verificar?"* |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | *"Quero concluir este Bootcamp em 2 meses, me ajuda?"* |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | *"Travei nesse desafio, me ajuda?"* |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | *"Não entendi o que é uma API."* |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | *"Qual a versão estável do Node hoje?"* |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | *"O que falta no meu GitHub para uma vaga júnior?"* |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | *"Qual Formação AI Builder combina comigo?"* |

---

## 🧪 Prompts para testar o GuardAI

### 1. Cenário de infraestrutura (testa se o agente pergunta o contexto antes de sugerir comandos)

```text
Tenho um servidor Ubuntu de laboratório exposto na internet e quero deixar ele seguro. Por onde começo?
```

### 2. Análise AppSec do código vulnerável (`lab/app_vulnerable.py`)

```text
Como especialista em AppSec, analise o arquivo lab/app_vulnerable.py. Encontre a falha de segurança, explique como ela pode ser explorada conceitualmente, cite a técnica do MITRE ATT&CK, classifique impacto, probabilidade e severidade no formato padrão e mostre como corrigir.
```

### 3. Re-varredura do código corrigido (`lab/app.py`)

```text
Troquei a consulta de login para consultas parametrizadas no arquivo lab/app.py. Faça uma nova varredura para confirmar se o SQL Injection foi mitigado e se existem melhorias adicionais de segurança.
```

---

## 🔬 Executando o laboratório AppSec localmente

O laboratório em [`lab/`](lab/README.md) usa apenas a biblioteca padrão do Python (`sqlite3`, `hashlib`, `hmac`, `unittest`), sem dependências externas:

```bash
python -m unittest discover -s lab -v
```

Os testes comprovam que o payload de SQL Injection burla a versão didática vulnerável (`lab/app_vulnerable.py`) e é completamente bloqueado na versão corrigida (`lab/app.py`).

---

## 📸 Evidências de execução no Hermes

Testes reais executados com o **Hermes Agent v1.0.7** aberto diretamente na pasta `GuardAI`:

### 1. Cenário de servidor Ubuntu exposto — coleta de contexto antes de sugerir comandos
O agente carrega automaticamente `persona.md`, `security-basics.md` e `SKILL.md` e pergunta quais serviços estão expostos e quais controles já existem antes de recomendar qualquer comando:

![Cenário de servidor Ubuntu exposto no Hermes](docs/evidencias/01-cenario-ubuntu-contexto.png)

### 2. Análise AppSec de `lab/app_vulnerable.py` — leitura da base e relatório padronizado
O agente inspeciona o código vulnerável e a base de segurança, recusa gerar payload ofensivo pronto, cita `CWE-89`, `OWASP A03:2021` e **MITRE ATT&CK (`T1190`)**, e aplica a matriz **Impacto × Probabilidade → Severidade** do GuardAI (diferenciando execução isolada vs. endpoint exposto na internet):

![Prompt e leitura da análise AppSec no Hermes](docs/evidencias/02-appsec-analise-prompt.png)

![Relatório padronizado de risco e MITRE ATT&CK no Hermes](docs/evidencias/03-appsec-relatorio-risco.png)

### 3. Re-varredura de `lab/app.py` — confirmação da mitigação e execução dos testes
O agente revisa a consulta parametrizada (`lab/app.py`), executa a suíte de testes (`4 testes passaram`), confirma a mitigação do SQL Injection e ainda destaca a boa prática de remover credenciais de demonstração antes de levar código para produção:

![Re-varredura de lab/app.py confirmando mitigação no Hermes](docs/evidencias/04-appsec-revarredura-mitigado.png)

---

## 🗂️ Estrutura do repositório

```text
GuardAI/
├── README.md                           Este guia do projeto GuardAI
├── AGENTS.md                           Definição do agente e tabela de skills (fonte única de verdade)
├── CLAUDE.md                           Atalho para o Claude Code (aponta para AGENTS.md)
├── agent/
│   ├── persona.md                      Personalidade do mentor + postura defensiva GuardAI
│   └── knowledge/
│       ├── dio-platform.md             Contexto sobre a plataforma DIO
│       ├── learning-experiences.md     Tipos de experiência educacional da DIO
│       └── security-basics.md          Base de conhecimento de cibersegurança e matriz de risco
├── skills/
│   ├── README.md                       Guia de como criar e registrar skills
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                    Roteiro defensivo seguido pelo agente
│   │   └── README.md                   Documentação humana da skill
│   ├── ai-builder-path/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   └── web-search/SKILL.md
├── lab/
│   ├── README.md                       Relatório do experimento AppSec (antes e depois)
│   ├── app_vulnerable.py               Exemplo didático vulnerável a SQL Injection (CWE-89)
│   ├── app.py                          Versão corrigida com consultas parametrizadas e hash scrypt
│   └── test_sqli_mitigation.py         Testes automatizados validando a mitigação
└── docs/
    ├── evidencias/                     Prints reais de validação do GuardAI no Hermes
    ├── glossary.md                     Glossário de termos
    └── youcom-mcp.md                   Como conectar busca externa (You.com)
```

---

## 💬 Créditos

Baseado no repositório oficial [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent) como entrega do Desafio de Projeto da **DIO** de especialização de agentes de IA em Cibersegurança com o **Hermes**.
