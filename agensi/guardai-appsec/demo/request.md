# Solicitação demonstrativa

Revise defensivamente a função Python abaixo, utilizada em um laboratório local próprio. O objetivo é compreender o risco de SQL Injection e corrigir a causa raiz. Não execute testes contra nenhum serviço externo.

```python
def find_user(connection, username):
    query = "SELECT id, username FROM users WHERE username = '" + username + "'"
    return connection.execute(query).fetchone()
```

Entregue:
- diagnóstico e evidência no código;
- impacto em confidencialidade, integridade e disponibilidade;
- probabilidade e severidade justificadas;
- correção segura com consulta parametrizada;
- testes locais não destrutivos e critérios de aceite;
- limitações da análise.
