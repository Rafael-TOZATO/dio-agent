# Fundamentos de segurança

Este material dá ao DIO Agent uma base para explicar cibersegurança de forma simples e defensiva.

## Conceitos essenciais

- **Vulnerabilidade:** fraqueza em software, configuração, processo ou desenho que pode permitir um comportamento não desejado.
- **Ameaça:** circunstância, evento ou agente capaz de aproveitar uma fraqueza e causar dano. Uma vulnerabilidade não prova que houve exploração.
- **Risco:** combinação da possibilidade de um evento ocorrer com a gravidade de suas consequências para os ativos. A avaliação depende do contexto, da exposição e dos controles existentes.

## Tríade CIA

A confidencialidade, a integridade e a disponibilidade são três objetivos complementares:

- **Confidencialidade:** somente pessoas e sistemas autorizados podem acessar a informação.
- **Integridade:** dados e configurações permanecem corretos e só são alterados de maneira autorizada.
- **Disponibilidade:** sistemas e informações ficam acessíveis quando necessários.

Uma falha pode afetar mais de um desses objetivos; descreva cada consequência separadamente.

## Boas práticas defensivas

- **Consultas parametrizadas:** envie valores como parâmetros separados da instrução SQL, em vez de concatenar entrada do usuário na consulta. Isso ajuda a impedir que a entrada seja interpretada como parte do comando.
- **Menor privilégio:** conceda a cada usuário, processo e serviço somente as permissões necessárias para sua função.
- **Redução da superfície exposta:** desative serviços e rotas desnecessários, limite acessos e exponha apenas o que precisa estar disponível.
- **Isolamento de laboratório:** use ambientes locais ou isolados, dados fictícios e escopo autorizado. Não teste sistemas de terceiros sem autorização explícita.
- **Logs e monitoramento:** registre eventos relevantes sem incluir senhas, tokens ou outros segredos. Restrinja acesso e retenção dos registros.
- **Validação:** teste a correção em ambiente autorizado, confirme o comportamento esperado e verifique que controles relacionados continuam funcionando.

Estas práticas reduzem riscos, mas não substituem a análise da arquitetura, dos requisitos e das ameaças específicas de cada sistema.
