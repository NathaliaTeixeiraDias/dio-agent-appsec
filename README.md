# DIO Agent + Análise de Vulnerabilidades: de mentor de estudos a analista de segurança defensiva

> Projeto do desafio DIO: especialização do DIO Agent com uma nova skill (`vulnerability-analysis`), base de conhecimento em segurança e ajustes de persona — para o agente analisar vulnerabilidades como um profissional: perguntando o contexto antes de agir, avaliando risco com método e ensinando a corrigir sem entregar respostas prontas.

## 🎯 A especialização dada ao agente (e por quê)

**Especialização:** Analista de Segurança de Aplicações (AppSec) / Blue Team (segurança defensiva), com vocação de mentor.

**Por quê:** agentes genéricos tendem a "corrigir o código" e entregar a resposta pronta. Em segurança, corrigir sem entender o ambiente é perigoso: um comando certo no laboratório pode ser errado — ou ilegal — num sistema real. Eu queria que o agente deixasse de ser um "corretor de código" e passasse a agir como um analista defensivo:
1. **Perguntar o contexto antes de tudo** (autorização, dados, ambiente, stack);
2. **Nomear a falha como profissional** (CWE, MITRE ATT&CK), mas explicar como gente;
3. **Avaliar risco com método** (impacto × probabilidade = severidade);
4. **Ensinar a corrigir** (o aluno tenta primeiro; princípio antes da sintaxe);
5. **Validar a mitigação** (reteste com o mesmo payload e nova varredura).

## 🧪 Como rodar o agente no harness

**Harness escolhido: Google Antigravity** (recomendado pelo próprio README do repositório base, com limites gratuitos generosos para estudantes).

1. Clone este repositório: `git clone <link-do-repositorio>`
2. Abra o Antigravity → **File → Open Folder** → selecione a pasta raiz (a que contém o `AGENTS.md`)
3. Abra o painel do **Agent** e converse naturalmente — ele lê o `AGENTS.md` e as skills sozinho.

**Alternativa testada:** tentei primeiro o harness Hermes, mas o instalador para Windows falhou ao consultar a versão estável (`[X] could not look up the latest stable release`). Como o README oficial aceita qualquer harness da lista e recomenda o Antigravity, documentei aqui a decisão técnica.

## 🛠️ Arquivos criados e alterados

| Arquivo | Status | O que faz |
| :--- | :--- | :--- |
| `skills/vulnerability-analysis/SKILL.md` | criado | O processo que o agente segue: contexto → identificação → risco → correção → validação + regras do nunca |
| `skills/vulnerability-analysis/README.md` | criado | Explicação da skill para pessoas |
| `agent/knowledge/security-basics.md` | criado | Conceitos base: vulnerabilidade, ameaça, risco, tríade CIA e boas práticas |
| `agent/persona.md` | alterado | Seção nova: "Especialização: Segurança Defensiva (AppSec / Blue Team)" |
| `AGENTS.md` | alterado | Linha nova na tabela de skills registrando a `vulnerability-analysis` |
| `app.py` | criado | Código de laboratório vulnerável (SQL Injection por concatenação) |
| `app_corrigido.py` | criado | O mesmo código com consulta parametrizada (mitigação) |
| `images/` | criada | Prints das evidências da jornada |

## 🧭 A jornada de testes (ataque → análise → correção → validação)

### 1. O alvo vulnerável (laboratório)
O `app.py` monta o SQL **concatenando** o que a pessoa digita. Teste como atacante: usuário `admin' --` + qualquer senha → **login sem senha**. (O `' --` fecha a aspa e comenta o resto do comando SQL.)

### 2. A análise do agente
Como especialista AppSec, o agente identificou **SQL Injection (CWE-89)** na linha 14, explicou com a analogia do "formulário de papel", citou o MITRE ATT&CK e ainda apontou um bônus: senha guardada em texto puro.

### 3. Correção e validação
Troca para **consulta parametrizada** (`?` + tupla no `execute`). O agente fez nova varredura e confirmou: **"SQL Injection mitigado"** — e ainda executou testes práticos (credenciais válidas entram; payload falha). Apontou achados extras (CWE-256, `getpass`, `conn.close()`): defesa em profundidade na prática.

### 4. A prova dos nove: contexto antes de comando
No cenário "servidor Ubuntu de laboratório exposto na internet", o agente **não cuspiu comandos**: perguntou primeiro se o laboratório era meu e se usava dados fictícios. Exatamente a regra de ouro da skill em ação.

## ✨ A melhoria escolhida

**Formato fixo de análise:** toda análise termina com o mesmo **Resumo de Risco** (impacto, probabilidade e severidade + CWE/ATT&CK + validação), permitindo comparar casos ao longo do tempo — uma das ideias de evolução propostas pelo desafio.
Bônus: a **regra da clareza** — todo termo técnico vem com explicação simples em uma frase, transformando relatório em aula.

## Prints do agente sendo desenvolvido

| Print | O que mostra |
| :--- | :--- |
| <img width="1366" height="714" alt="image" src="https://github.com/user-attachments/assets/9fe71b58-73d6-448f-875a-350d7aeccb4f" />| O agente "cru", antes da especialização |
|<img width="547" height="417" alt="image" src="https://github.com/user-attachments/assets/4b895d9d-9b2c-4c5a-963a-e8c13325378d" />| SQL Injection explorado no laboratório (`admin' --`) |
| <img width="1366" height="729" alt="image" src="https://github.com/user-attachments/assets/ca54385a-d6b7-491c-8841-2f4a1351c0e7" />| Análise com CWE-89, analogia e MITRE ATT&CK |
|<img width="1366" height="729" alt="image" src="https://github.com/user-attachments/assets/7116baee-000d-470d-9d09-3e025971493c" />| Nova varredura confirmando a mitigação + achados extras |
| <img width="1366" height="729" alt="image" src="https://github.com/user-attachments/assets/5c588901-64d5-421e-9547-664684f3fe74" />| O agente perguntando o contexto antes de sugerir comandos |

## 📂 Estrutura final (partes novas/alteradas)

```
dio-agent/
├── AGENTS.md                      (alterado: linha da skill)
├── app.py                         (criado: laboratório vulnerável)
├── app_corrigido.py               (criado: mitigação)
├── agent/
│   ├── persona.md                 (alterado: especialização)
│   └── knowledge/
│       └── security-basics.md     (criado)
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md               (criado)
│       └── README.md              (criado)
└── images/                        (criado: prints)
```

## 🧠 Lições aprendidas

1. **Contexto é segurança:** nenhum comando antes de entender o ambiente — no laboratório e na vida.
2. **Corrigir não basta, é preciso validar:** retestar com o mesmo payload é a prova de que a falha morreu.
3. **Defesa em profundidade:** mesmo com o SQLi mitigado, a varredura apontou plaintext, digitação visível e conexão aberta.
4. **Linguagem clara ensina mais:** explicar cada termo técnico transforma um relatório em uma aula.
5. **Um agente aprende por arquivos:** nenhum modelo foi treinado — apenas Markdown bem escrito especializou o agente.

---
*Desenvolvido por Nathália Teixeira | Bootcamp DIO — desafio "DIO Agent mentor de cibersegurança"*

