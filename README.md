 <div align="center">

<img src="GuardAI_%20Mentor%20de%20Seguran%C3%A7a%20Neon.gif" alt="GuardAI: Mentor de Segurança Neon" width="100%" />

# 🤖 DIO Agent — GuardAI AppSec & Defensive Lab

**Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me), agora ampliado com análise defensiva de vulnerabilidades, segurança de aplicações e governança de riscos.**

[![DIO](https://img.shields.io/badge/DIO-Agent%20AppSec%20Lab-00B4D8?style=for-the-badge&logo=github&logoColor=white)](https://dio.me)
[![IA](https://img.shields.io/badge/Inteligência-Artificial-8B5CF6?style=for-the-badge&logo=openai&logoColor=white)](#especializacao-guardai)
[![Security](https://img.shields.io/badge/Foco-Segurança%20Defensiva-10B981?style=for-the-badge&logo=shield&logoColor=white)](#especializacao-guardai)
[![MITRE](https://img.shields.io/badge/Framework-MITRE%20ATT%26CK-6366F1?style=for-the-badge&logo=securityscorecard&logoColor=white)](#especializacao-guardai)
[![Python](https://img.shields.io/badge/Python-3-F59E0B?style=for-the-badge&logo=python&logoColor=white)](#laboratorio-local)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](#laboratorio-local)
[![Status](https://img.shields.io/badge/Status-Pronto%20para%20Validação-22C55E?style=for-the-badge&logo=checkmarx&logoColor=white)](#validacao)

**ESTUDE • PRATIQUE • PROTEJA • EVOLUA**

</div>

## 📌 Sobre o projeto

O **DIO Agent** é um agente de Inteligência Artificial desenvolvido para acompanhar estudantes durante sua jornada de aprendizagem na DIO.

Ele conhece as experiências da plataforma, incluindo Bootcamps, Formações, Cursos, Desafios e oportunidades de desenvolvimento profissional, auxiliando na organização dos estudos, resolução de problemas e planejamento de carreira.

Com a extensão **GuardAI — AppSec & Defensive Lab**, o projeto amplia suas capacidades para o contexto de segurança da informação, incorporando orientação para análise defensiva de vulnerabilidades, investigação técnica, contextualização de ameaças e priorização de correções.

A proposta integra aprendizagem, Inteligência Artificial e fundamentos de cibersegurança em um ambiente orientado à prática.

### 🎯 Objetivos

- Desenvolver uma experiência de aprendizagem assistida por IA.
- Facilitar o planejamento e a organização dos estudos.
- Apoiar a resolução orientada de desafios técnicos.
- Aplicar conceitos de segurança defensiva e AppSec.
- Estruturar análises de vulnerabilidades e riscos.
- Incentivar boas práticas de desenvolvimento seguro.
- Integrar referências de segurança e governança tecnológica.

## ✨ Três conceitos fundamentais

- 🧠 **Agente de IA:** diferente de um chatbot convencional, um agente pode interpretar objetivos, consultar informações, planejar etapas e executar ações dentro das capacidades e permissões do ambiente.
- 🖥️ **Harness:** ambiente de execução que disponibiliza ferramentas e recursos para o agente. O mesmo agente pode funcionar em diferentes harnesses compatíveis.
- 🧩 **Skill:** habilidade especializada, documentada em um guia de execução, que orienta o agente na realização de determinadas tarefas.

Esses conceitos e outros termos técnicos estão disponíveis no [Glossário](docs/glossary.md).

## 🚀 Comece em 3 passos

### 1. Instale um harness

Recomendamos o **Google Antigravity** para quem está começando. Entretanto, o projeto contempla diferentes ambientes compatíveis.

| Harness | Documentação oficial |
|:---|:---|
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2. Baixe o DIO Agent

Existem duas maneiras de obter o projeto:

**Com Git:**

```bash
git clone https://github.com/digitalinnovationone/dio-agent.git
```

**Sem Git:**

1. Acesse o repositório no GitHub.
2. Clique no botão verde **Code**.
3. Selecione **Download ZIP**.
4. Extraia os arquivos.

Abra no harness a pasta principal do projeto, onde está localizado o arquivo `AGENTS.md`.

O harness utiliza esse arquivo como referência para compreender as instruções e o contexto do agente.

### 3. Comece a conversar

Interaja naturalmente com o agente, apresentando seu objetivo, contexto e resultado esperado.

Você pode solicitar um plano de estudos, explicações técnicas, auxílio em desafios, pesquisas ou análises defensivas.

Consulte os [Modelos de Prompt](#modelos-de-prompt) para conhecer exemplos de utilização.

## 🧩 Skills do agente

As skills representam as competências especializadas disponíveis para orientar as atividades do DIO Agent.

| Skill | Finalidade | Exemplo de solicitação |
|:---|:---|:---|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza conteúdos, prioridades e cronogramas. | Quero concluir este Bootcamp em 2 meses. |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Orienta a resolução de desafios sem entregar diretamente a resposta. | Estou travado neste desafio. |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos técnicos com analogias e exemplos. | Explique como funciona uma API. |
| [Pesquisa na web](skills/web-search/SKILL.md) | Pesquisa informações atuais e apresenta fontes. | Qual é a versão estável do Node.js? |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Avalia projetos, GitHub e apresentação profissional. | Analise meu portfólio para uma vaga júnior. |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Orienta a evolução na carreira AI Builder. | Qual formação devo priorizar? |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Estrutura investigações defensivas e avaliação de riscos. | Analise este código do meu laboratório local. |

A pesquisa na web utiliza os recursos disponibilizados pelo harness. Quando não houver busca integrada, consulte a documentação de [integração com You.com](docs/youcom-mcp.md).

## 🛡️ Especialização GuardAI

**GuardAI — AppSec & Defensive Lab** é a extensão orientada à segurança defensiva do projeto.

Seu propósito é aproximar o aprendizado de Inteligência Artificial das práticas de segurança de aplicações, análise técnica e governança de riscos.

### Áreas de atuação

| Especialidade | Aplicação |
|:---|:---|
| Application Security | Avaliação de segurança de aplicações e código. |
| Vulnerability Analysis | Identificação, contextualização e classificação de vulnerabilidades. |
| Threat Intelligence | Interpretação de informações relacionadas a ameaças. |
| MITRE ATT&CK | Referência para contextualização de técnicas e comportamentos adversários. |
| CIA Triad | Avaliação dos princípios de confidencialidade, integridade e disponibilidade. |
| Risk Governance | Organização e priorização de riscos e medidas corretivas. |
| Secure Development | Orientação para práticas de desenvolvimento seguro. |

### 🔐 Abordagem de segurança

O GuardAI adota uma abordagem defensiva baseada em:

1. Identificação de possíveis vulnerabilidades.
2. Investigação do contexto técnico.
3. Avaliação dos impactos potenciais.
4. Classificação e priorização de riscos.
5. Orientação para mitigação e correção.
6. Registro dos resultados e recomendações.

**Princípio operacional:** as análises devem ocorrer em ambientes próprios, autorizados ou expressamente disponibilizados para avaliação.

O objetivo é fortalecer a prevenção, a proteção e a maturidade de segurança, não executar atividades de exploração não autorizada.

## 🧪 Laboratório local

O projeto apresenta uma proposta de laboratório baseada em:

<div align="center">

[![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)

</div>

### Tecnologias

- **Python 3:** linguagem utilizada como referência para desenvolvimento e automação.
- **SQLite:** banco de dados relacional leve para persistência local de informações.

### Finalidade do ambiente

- Apoiar experimentações controladas.
- Organizar dados de análises.
- Desenvolver exemplos de automação.
- Estudar conceitos de segurança de aplicações.
- Estruturar registros técnicos de vulnerabilidades.

A presença dessas tecnologias no projeto não significa que todas as funcionalidades estejam implementadas ou operacionalmente validadas.

## 📝 Modelos de prompt

Os exemplos abaixo podem ser copiados e adaptados conforme o objetivo de aprendizagem.

### 🗺️ Plano de estudos

```text
Quero montar um plano de estudos.

- Meu objetivo: [objetivo profissional ou acadêmico]
- Formação ou Bootcamp: [nome ou link]
- Conhecimentos atuais: [descrever]
- Meu nível: [iniciante, intermediário ou avançado]
- Tempo disponível: [horas por dia]
- Prazo desejado: [período]

Organize um cronograma com etapas, prioridades e metas.
```

### 💻 Destravar desafio

```text
Estou com dificuldades em um desafio técnico.

- Desafio: [nome ou descrição]
- Linguagem: [linguagem utilizada]
- O que já tentei: [descrever]
- Erro encontrado: [mensagem ou comportamento]

Analise o problema e conduza a resolução
por etapas, explicando o raciocínio.
```

### 🧠 Explicar conceito

```text
Quero compreender um conceito técnico.

- Assunto: [conceito]
- Meu nível: [iniciante ou intermediário]
- Objetivo: [onde pretendo aplicar]

Explique com fundamentos técnicos,
analogias e exemplos práticos.
```

### 🌐 Pesquisa na web

```text
Preciso pesquisar uma informação atualizada.

- Tema: [assunto]
- Contexto: [descrever]
- Objetivo: [resultado esperado]

Pesquise informações recentes,
compare os resultados e apresente
as fontes utilizadas.
```

### 📂 Revisão de portfólio

```text
Quero avaliar meu portfólio profissional.

- GitHub: [link]
- LinkedIn: [link]
- Área de interesse: [área]
- Objetivo profissional: [objetivo]

Analise a organização dos projetos,
a documentação, a apresentação técnica
e os pontos que precisam de melhoria.
```

### 🤖 Caminho AI Builder

```text
Quero desenvolver minha trajetória
na carreira AI Builder.

- Conhecimentos atuais: [descrever]
- Experiência com IA: [descrever]
- Linguagens conhecidas: [descrever]
- Objetivo profissional: [descrever]
- Tempo disponível: [informar]

Apresente uma sequência de aprendizagem
com competências e projetos práticos.
```

### 🛡️ Análise de vulnerabilidades

```text
Quero realizar uma análise defensiva
em um ambiente autorizado.

- Ambiente: [laboratório local]
- Tecnologia: [linguagem ou framework]
- Código ou componente: [informar]
- Objetivo da análise: [descrever]

Identifique possíveis vulnerabilidades,
explique os impactos técnicos,
contextualize os riscos e apresente
recomendações de mitigação.

Organize os resultados de forma técnica,
priorizando as correções necessárias.
```

---

## 📊 Frameworks e referências técnicas

O GuardAI utiliza como referências conceituais:

| Referência | Aplicação |
|:---|:---|
| MITRE ATT&CK | Classificação e contextualização de técnicas adversárias. |
| CIA Triad | Confidencialidade, integridade e disponibilidade. |
| Application Security | Segurança de aplicações. |
| Risk Management | Identificação, avaliação e tratamento de riscos. |
| Secure Development | Princípios de desenvolvimento seguro. |

Essas referências oferecem uma base para organizar análises, documentar evidências e estruturar recomendações.

## 🔎 Validação

O projeto está identificado como **Pronto para Validação**.

A validação técnica deve considerar:

- Integridade dos arquivos e documentação.
- Reconhecimento correto do `AGENTS.md` pelo harness.
- Disponibilidade e acionamento das skills.
- Funcionamento dos fluxos de interação.
- Consistência das análises defensivas.
- Organização dos resultados e recomendações.
- Funcionamento das integrações utilizadas.

O selo de status representa a etapa declarada do projeto, não uma certificação de segurança ou auditoria independente.

## 📚 Documentação

| Documento | Conteúdo |
|:---|:---|
| [Glossário](docs/glossary.md) | Conceitos e terminologias do projeto. |
| [Integração You.com](docs/youcom-mcp.md) | Orientações para conexão com pesquisa na web. |
| [Plano de estudos](skills/study-plan/SKILL.md) | Instruções da skill de aprendizagem. |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Orientações para resolução de desafios. |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Estrutura de explicações técnicas. |
| [Pesquisa na web](skills/web-search/SKILL.md) | Orientações de pesquisa. |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Critérios de avaliação de portfólio. |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Orientação de carreira. |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Procedimentos de análise defensiva. |

---

<p align="center">
  <a href="https://rafael-tozato-hub.vercel.app/"><img src="https://img.shields.io/badge/Hub_Profissional-Acessar-BFDBFE?style=flat-square&logo=vercel&logoColor=1E3A8A&labelColor=EFF6FF" alt="Hub Profissional"></a>
  <a href="https://tozato-ai-core.vercel.app/"><img src="https://img.shields.io/badge/Tozato_AI_Core-Acessar-BFDBFE?style=flat-square&logo=vercel&logoColor=1E3A8A&labelColor=EFF6FF" alt="Tozato AI Core"></a>
  <a href="Curr%C3%ADculo_Executivo_Rafael_Ornelas_Tozato.pdf"><img src="https://img.shields.io/badge/Curr%C3%ADculo_Executivo-PDF-BBF7D0?style=flat-square&logo=adobeacrobatreader&logoColor=14532D&labelColor=F0FDF4" alt="Currículo Executivo"></a>
  <a href="https://www.linkedin.com/in/rafaeltozato81"><img src="https://img.shields.io/badge/LinkedIn-Perfil-BAE6FD?style=flat-square&logo=linkedin&logoColor=0C4A6E&labelColor=F0F9FF" alt="LinkedIn"></a>
  <a href="https://github.com/Rafael-TOZATO"><img src="https://img.shields.io/badge/GitHub-Reposit%C3%B3rios-CBD5E1?style=flat-square&logo=github&logoColor=0F172A&labelColor=F8FAFC" alt="GitHub"></a>
  <br>
  <a href="https://www.agensi.io/creators/rafael-ornelas-tozato"><img src="https://img.shields.io/badge/Agensi.io-Creator-BFDBFE?style=flat-square&logoColor=1E3A8A&labelColor=EFF6FF" alt="Agensi.io"></a>
  <a href="https://medium.com/@ornelas.tozato"><img src="https://img.shields.io/badge/Medium-Artigos-E9D5FF?style=flat-square&logo=medium&logoColor=581C87&labelColor=FAF5FF" alt="Medium"></a>
  <a href="https://dev.to/rafaeltozato"><img src="https://img.shields.io/badge/DEV-Community-E2E8F0?style=flat-square&logo=devdotto&logoColor=1E293B&labelColor=F8FAFC" alt="DEV Community"></a>
  <a href="https://learn.microsoft.com/pt-br/users/rafaelornelastozato-2209"><img src="https://img.shields.io/badge/Microsoft_Learn-Transcript-E0F2FE?style=flat-square&logo=microsoft&logoColor=0369A1&labelColor=F0F9FF" alt="Microsoft Learn"></a>
  <a href="mailto:ornelas.tozato@gmail.com"><img src="https://img.shields.io/badge/E--mail-Contato-FECDD3?style=flat-square&logo=gmail&logoColor=881337&labelColor=FFF1F2" alt="E-mail"></a>
</p>

---

<div align="center">

**DIO Agent — GuardAI AppSec & Defensive Lab**

Inteligência Artificial • Aprendizagem • Segurança Defensiva • Governança de Riscos

**ESTUDE • PRATIQUE • PROTEJA • EVOLUA**

</div>
