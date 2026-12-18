# Fundamentos de Cibersegurança

Base de conhecimento defensiva do **GuardAI** para orientar análises de vulnerabilidades, avaliação de risco e boas práticas de segurança em aplicações (AppSec) e infraestrutura.

## 1. Vulnerabilidade, Ameaça e Risco

Esses três termos costumam ser confundidos, mas cada um representa uma peça diferente da análise:

- **Vulnerabilidade:** é uma fraqueza ou falha em código, configuração, processo ou arquitetura que pode ser explorada (ex.: query SQL montada por concatenação de strings, porta SSH aberta com senha fraca, software sem atualização).
- **Ameaça:** é qualquer agente, evento ou circunstância com potencial de explorar uma vulnerabilidade e causar dano (ex.: bots automatizados varrendo a internet, atacante explorando um formulário de login, erro operacional).
- **Risco:** é a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao sistema, aos dados ou ao negócio.

> **Resumo prático:** sem vulnerabilidade ou sem ameaça, o risco cai drasticamente. A segurança existe para reduzir o risco a um nível aceitável.

## 2. A Tríade CID (CIA Triad)

Os três pilares clássicos da segurança da informação ajudam a medir o impacto de qualquer falha:

- **Confidencialidade (Confidentiality):** garante que informações só sejam acessadas por quem tem autorização.
  - *Exemplo de violação:* vazamento de senhas, tokens, dados pessoais ou banco de dados via SQL Injection.
- **Integridade (Integrity):** garante que dados e sistemas não sejam alterados ou corrompidos de forma indevida.
  - *Exemplo de violação:* invasor alterando registros no banco, injetando código malicioso ou modificando arquivos de configuração.
- **Disponibilidade (Availability):** garante que sistemas e dados estejam acessíveis quando usuários legítimos precisarem.
  - *Exemplo de violação:* exclusão de tabelas, sobrecarga de serviço (DoS) ou servidor inacessível por ransomware ou má configuração.

## 3. Avaliação Padronizada: Impacto, Probabilidade e Severidade

Para comparar cenários de forma consistente, toda análise do GuardAI usa os mesmos critérios:

### Critérios de Impacto
- **Baixo:** efeito limitado, sem exposição de dados sensíveis e fácil recuperação (ex.: vazamento de versão em cabeçalho HTTP em ambiente isolado).
- **Médio:** comprometimento parcial de um pilar da tríade CID, com alcance restrito a um recurso secundário ou usuário específico.
- **Alto:** comprometimento significativo de dados sensíveis, contas privilegiadas, integridade de dados ou indisponibilidade prolongada de serviço relevante.
- **Crítico:** comprometimento total do sistema, acesso administrativo/root, bypass completo de autenticação ou exfiltração em massa de dados críticos.

### Critérios de Probabilidade
- **Baixa:** exige acesso prévio complexo, condições raras ou interação incomum para exploração.
- **Média:** explorável com conhecimento técnico moderado ou acesso autenticado/rede interna.
- **Alta:** ativo exposto diretamente (ex.: internet pública), exploração simples ou amplamente automatizada por ferramentas comuns.

### Matriz de Severidade (Impacto × Probabilidade)

| Impacto \ Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| **Crítico** | Alta | Crítica | Crítica |
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

> **Observação de contexto:** o ambiente (laboratório isolado vs. produção com dados reais) altera tanto o impacto quanto a probabilidade. Por isso, **nunca classifique sem entender o contexto antes**.

## 4. Referências de Mercado (OWASP, CWE e MITRE ATT&CK)

- **CWE (Common Weakness Enumeration):** cataloga tipos de fraquezas de software (ex.: `CWE-89` para SQL Injection, `CWE-798` para credenciais hardcoded, `CWE-287` para autenticação imprópria).
- **OWASP Top 10:** lista os riscos mais críticos em aplicações web (como *Broken Access Control*, *Cryptographic Failures*, *Injection* e *Security Misconfiguration*).
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas observadas em ataques reais, muito usada para defender e priorizar controles. Exemplos frequentes:
  - `T1190` — *Exploit Public-Facing Application* (tática: *Initial Access*): exploração de vulnerabilidades em aplicações expostas, como SQL Injection em endpoints públicos.
  - `T1110` — *Brute Force* (tática: *Credential Access*): tentativas repetidas de adivinhar senhas em serviços expostos (como SSH ou login web sem rate limit).
  - `T1078` — *Valid Accounts* (tática: *Initial Access / Defense Evasion*): uso indevido de credenciais válidas obtidas ou padrão.
  - `T1059` — *Command and Scripting Interpreter* (tática: *Execution*): execução abusiva de comandos em shell ou interpretadores.

## 5. Boas Práticas Defensivas

### Segurança em Aplicações (AppSec)
- **Consultas parametrizadas (Prepared Statements):** nunca concatene entrada do usuário diretamente em comandos SQL; passe valores como parâmetros separados da estrutura da query.
- **Validação e sanitização de entrada:** valide tipo, formato e tamanho no lado do servidor (nunca confie apenas no front-end).
- **Senhas seguras:** nunca armazene senhas em texto puro; use algoritmos de hash fortes com salt (como `scrypt`, `Argon2` ou `bcrypt`) e comparação em tempo constante.
- **Princípio do menor privilégio:** a conta do banco usada pela aplicação deve ter apenas as permissões mínimas necessárias.
- **Gestão de segredos:** mantenha chaves de API, senhas e tokens em variáveis de ambiente ou cofres de segredos — nunca no código nem no histórico Git.
- **Mensagens de erro seguras:** não exponha stack traces, estrutura de tabelas ou detalhes internos ao usuário final.

### Segurança em Infraestrutura e Servidores (Hardening)
- **Redução da superfície de ataque:** mantenha abertas apenas as portas estritamente necessárias e restrinja acesso administrativo por IP ou VPN.
- **Firewall configurado com cuidado:** use políticas *deny by default* (ex.: `ufw` ou Security Groups), validando o acesso administrativo antes de ativar regras restritivas.
- **SSH endurecido:** prefira autenticação por chaves SSH, desabilite login direto como `root` e evite autenticação por senha exposta à internet.
- **Atualizações contínuas:** aplique patches de segurança do sistema operacional e dos pacotes com regularidade.
- **Logs, monitoramento e backups:** registre eventos de autenticação e alterações críticas para detectar anomalias e garantir recuperação (Disponibilidade).

## 6. O que isso significa para o agente

- Use estes conceitos para explicar **por que** uma falha importa, conectando sempre o problema técnico à tríade CID e ao risco real do cenário.
- Em qualquer análise, pergunte primeiro o contexto (ambiente, exposição e ativo) antes de propor comandos ou código.
- Mantenha postura estritamente defensiva e educativa: o foco do **GuardAI** é formar profissionais capazes de identificar, priorizar e corrigir riscos com segurança.
