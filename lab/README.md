# Laboratório AppSec — SQL Injection (Antes, Análise GuardAI e Depois)

Este diretório documenta a prática de **AppSec** do desafio: testar uma função de login vulnerável, aplicar a análise padronizada do **GuardAI** (com impacto, probabilidade, severidade e MITRE ATT&CK), corrigir com consultas parametrizadas e validar a mitigação.

## Arquivos do laboratório

- [`app_vulnerable.py`](app_vulnerable.py): código didático vulnerável que concatena entrada do usuário direto na query SQL e compara senhas em texto puro.
- [`app.py`](app.py): código corrigido com consulta parametrizada (`?`), hash `scrypt` + salt aleatório e comparação em tempo constante (`hmac.compare_digest`).
- [`test_sqli_mitigation.py`](test_sqli_mitigation.py): testes automatizados que comprovam a vulnerabilidade no código original e o bloqueio completo na versão corrigida.

---

## Relatório de Análise de Vulnerabilidade — GuardAI (Antes: `app_vulnerable.py`)

- **Cenário / Ativo:** função `login_vulnerable` em `lab/app_vulnerable.py` (módulo de autenticação com SQLite)
- **Ambiente e Exposição:** laboratório local de demonstração (classificação considerando exposição típica de uma aplicação web de login)

### 1. Vulnerabilidade identificada
- **Falha:** SQL Injection na autenticação (concatenação direta de entrada do usuário na query SQL) + armazenamento de senhas em texto puro
- **Referência:** `CWE-89` (SQL Injection), `CWE-256` (Plaintext Storage of a Password) e `OWASP A03:2021 – Injection`
- **Causa raiz:** os valores `username` e `password` são interpolados diretamente em uma f-string SQL. O banco deixa de distinguir o que é estrutura do comando SQL e o que é dado fornecido pelo usuário.

### 2. Ameaça, exploração conceitual e MITRE ATT&CK
- **Ameaça:** usuário mal-intencionado ou scanner automatizado tentando obter acesso não autorizado sem conhecer credenciais válidas.
- **Como ocorre (conceitual):** ao enviar caracteres de controle SQL (como aspas simples e marcadores de comentário) no campo de usuário ou senha, a cláusula `WHERE` é alterada logicamente para sempre retornar verdadeiro ou ignorar a checagem de senha, resultando em bypass de autenticação (inclusive como conta `admin`).
- **MITRE ATT&CK:** *Initial Access* — `T1190 – Exploit Public-Facing Application` (e potencialmente `T1078 – Valid Accounts` após obter ou personificar credenciais).

### 3. Avaliação de risco (Tríade CID)

| Critério | Classificação | Justificativa |
|---|---|---|
| **Impacto** | **Crítico** | Bypass completo de autenticação (incluindo acesso `admin`), comprometendo **Confidencialidade** (dados e senhas em texto puro) e **Integridade** (ações administrativas indevidas). |
| **Probabilidade** | **Alta** | Em um endpoint exposto, a falha é trivial de detectar e amplamente automatizada por scanners comuns. |
| **Severidade final** | **Crítica** | Impacto Crítico × Probabilidade Alta na matriz de `agent/knowledge/security-basics.md`. |

### 4. Orientação de correção (defensiva)
1. **Ação prioritária:** substituir a concatenação de strings por **consultas parametrizadas (Prepared Statements)** usando placeholders (`?` no `sqlite3`), garantindo que a entrada do usuário seja tratada estritamente como dado.
2. **Ações complementares (defesa em profundidade):**
   - armazenar senhas com hash forte + salt (`hashlib.scrypt`) em vez de texto puro;
   - verificar hashes com comparação em tempo constante (`hmac.compare_digest`);
   - validar tipo e tamanho máximo das entradas no servidor.

### 5. Validação pós-correção (`app.py`)
Após aplicar as correções em [`app.py`](app.py), execute os testes automatizados para confirmar que o SQL Injection foi mitigado:

```bash
python -m unittest discover -s lab -v
```

Resultado esperado:
- `test_vulnerable_version_allows_sqli_bypass` confirma a falha no código didático antigo;
- `test_secure_version_blocks_sqli_payloads` confirma que todos os payloads de injeção são bloqueados em `app.py`;
- `test_valid_credentials_work_in_both_versions` e `test_invalid_password_rejected_in_secure_version` confirmam que o login legítimo segue intacto.
