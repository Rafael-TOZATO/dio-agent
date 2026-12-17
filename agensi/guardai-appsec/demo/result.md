# Análise defensiva — SQL Injection em consulta Python

## 1. Resumo executivo
A função `find_user` concatena diretamente o valor de `username` à instrução SQL. Isso cria uma condição de SQL Injection caso a entrada seja controlável por um usuário e alcance o banco sem validação ou parametrização. A correção recomendada é utilizar parâmetros vinculados pelo driver.

**Prioridade sugerida:** alta, condicionada à exposição real da função e aos privilégios da conexão. Trata-se de análise estática do trecho fornecido, não de confirmação de exploração.

## 2. Escopo e premissas
- **Ambiente informado:** laboratório local próprio.
- **Ativo analisado:** função Python `find_user`.
- **Banco/driver:** não especificados.
- **Autorização:** o solicitante declarou que o código pertence a um laboratório próprio.
- **Limitação:** não foram fornecidos esquema, configuração do banco, controles de acesso ou caminho de entrada.

## 3. Achado
| Campo | Avaliação |
|---|---|
| Identificador | GAI-001 |
| Categoria | SQL Injection |
| Evidência | Concatenação de `username` na string SQL |
| Causa raiz | Dados externos tratados como parte da instrução SQL |
| Referência | CWE-89, quando aplicável ao driver e ao contexto |

A evidência observável é a construção da consulta com operador de concatenação. A possibilidade de exploração depende de a entrada ser controlável e de como o driver interpreta a instrução.

## 4. Impacto
- **Confidencialidade:** possível leitura de registros além do usuário pretendido.
- **Integridade:** dependendo das permissões e do driver, possível alteração indevida de dados.
- **Disponibilidade:** consultas manipuladas podem causar erros ou consumo indevido de recursos.

Não há evidência fornecida de que qualquer impacto tenha ocorrido.

## 5. Probabilidade e severidade
- **Probabilidade: média.** A entrada é concatenada sem parametrização; faltam informações sobre exposição, autenticação e controles.
- **Severidade: alta, provisória.** O impacto potencial pode envolver dados e operações do banco, mas a classificação deve ser revista após confirmar privilégios, exposição e sensibilidade dos registros.

Essas classificações são qualitativas e não equivalem a uma pontuação CVSS.

## 6. Correção recomendada
Substitua a concatenação por parâmetros vinculados:

```python
def find_user(connection, username):
    query = "SELECT id, username FROM users WHERE username = ?"
    return connection.execute(query, (username,)).fetchone()
```

O marcador `?` é comum no SQLite. Para outros drivers, utilize o formato de placeholder documentado pelo driver correspondente. Não monte SQL concatenando valores externos.

## 7. Validação segura
Em ambiente local de teste:
1. Verifique que um usuário existente retorna somente o registro esperado.
2. Verifique que um usuário inexistente retorna `None`.
3. Verifique que entradas contendo aspas são tratadas como valores literais.
4. Confirme que a consulta permanece parametrizada no código.
5. Execute a suíte de testes com dados fictícios e banco descartável.

**Critério de aceite:** entradas são transmitidas como parâmetros, não alteram a estrutura da instrução SQL e os casos válidos e inválidos mantêm o comportamento esperado.

## 8. Próximas etapas
- Confirmar o driver e a versão do banco.
- Revisar outras consultas que recebem dados externos.
- Verificar se a conta de banco possui somente os privilégios necessários.
- Adicionar testes de regressão e revisão de código.

## 9. Limitações
Esta análise foi baseada exclusivamente no trecho apresentado. Não houve execução de scanner, teste de intrusão, conexão com banco real ou verificação de produção.
