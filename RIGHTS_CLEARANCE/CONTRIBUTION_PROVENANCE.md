# Proveniência das contribuições no fork

Este inventário distingue o conteúdo herdado do upstream das contribuições adicionadas ao fork. Ele não substitui uma auditoria linha a linha nem constitui declaração de titularidade jurídica.

## Arquivos herdados ou adaptados do upstream

- `AGENTS.md`: arquivo upstream modificado no fork; manter atribuição e não relicenciar o conteúdo preexistente.
- `README.md`: arquivo upstream modificado; separar claramente texto original da DIO de adições do mantenedor.
- `agent/persona.md`: arquivo upstream modificado; não tratar o conteúdo herdado como contribuição exclusiva.
- Demais arquivos do núcleo DIO Agent: permanecem identificados como conteúdo de origem upstream, salvo prova documental em contrário.

## Contribuições adicionadas ao fork

A comparação pública entre o upstream `digitalinnovationone/dio-agent:main` e o fork `Rafael-TOZATO/dio-agent:main` identificou os seguintes arquivos adicionados pelo histórico do fork:

- `agent/knowledge/security-basics.md`
- `app.py`
- `skills/vulnerability-analysis/SKILL.md`
- `skills/vulnerability-analysis/README.md`
- `agensi/guardai-appsec/SKILL.md`
- `agensi/guardai-appsec/AGENTS.md`
- `agensi/guardai-appsec/README.md`
- `agensi/guardai-appsec/demo/request.md`
- `agensi/guardai-appsec/demo/result.md`
- `agensi/guardai-appsec/tools/risk_triage.py`
- `agensi/guardai-appsec/tests/test_risk_triage.py`

A origem e autoria de cada linha devem ser confirmadas por histórico de commits, registros de desenvolvimento e eventuais materiais de terceiros antes de qualquer declaração de exclusividade.

## Regra de publicação

A pasta `agensi/guardai-appsec` é empacotada isoladamente. Os arquivos do agente original não são copiados para o ZIP. Não adicionar uma licença abrangente à raiz do fork enquanto a licença dos componentes upstream não estiver definida.
