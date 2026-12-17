# GuardAI AppSec — Skill para análise defensiva

Transforme código, logs sanitizados e evidências autorizadas em diagnósticos de segurança claros, prioridades de correção e critérios de validação.

## O que entrega
- Revisão defensiva de código e configurações fornecidos.
- Identificação de causa raiz e condições de risco.
- Avaliação qualitativa de confidencialidade, integridade e disponibilidade.
- Priorização por probabilidade e severidade, com justificativa.
- Recomendações de mitigação e validação local não destrutiva.
- Referências CWE e MITRE ATT&CK quando tecnicamente aplicáveis.

## Como usar
1. Instale a skill em um agente compatível com o padrão SKILL.md.
2. Informe o objetivo da análise, a stack e o escopo autorizado.
3. Compartilhe somente trechos ou arquivos sanitizados.
4. Solicite a análise e revise as premissas antes de aplicar correções.

## Segurança e privacidade
A skill não precisa de API keys, contas externas, acesso à rede ou variáveis de ambiente. Não envie credenciais, tokens, dados pessoais ou informações confidenciais. A análise é limitada ao material fornecido e ao escopo autorizado.

## Ferramenta auxiliar
`tools/risk_triage.py` organiza uma classificação qualitativa. Requer Python 3.10+ e usa apenas a biblioteca padrão. Não realiza varredura, exploração, conexão de rede ou alteração de sistemas.

## Estrutura
- `SKILL.md`: instruções operacionais e limites de segurança.
- `AGENTS.md`: regras de execução do agente.
- `demo/request.md`: solicitação demonstrativa.
- `demo/result.md`: exemplo completo de entrega.
- `tools/risk_triage.py`: triagem qualitativa local.
- `tests/`: testes automatizados da ferramenta.

## Limitações conhecidas
A skill não substitui pentest autorizado, scanner especializado, auditoria independente, análise forense ou validação em ambiente de produção. As classificações são qualitativas e dependem da qualidade das evidências fornecidas.
