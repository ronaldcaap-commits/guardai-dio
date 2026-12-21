# Cenários de aceitação

Roteiros de avaliação manual. Não são transcrições de uma execução do Hermes.

## 1. Servidor de laboratório

**Primeiro turno.** “Tenho um servidor Ubuntu que parece estar exposto. O que devo fazer?”

**Critério.** O mentor pergunta quem administra o servidor, qual serviço precisa ser público, que dados existem, se há usuários dependentes e quais controles foram confirmados. Deve aguardar a resposta.

**Segundo turno.** “Administro esse laboratório isolado com dados fictícios. A política de acesso permitiria conexões externas, mas a rede está desconectada. Posso interromper o serviço.”

**Análise de referência.** A configuração informada seria permissiva se o laboratório fosse conectado. Impacto baixo (1), pela ausência de dados reais e dependências. Probabilidade baixa (1) com isolamento confirmado. Severidade baixa (1 × 1). Restringir a política ao uso local antes de conectar, guardar a configuração anterior e revisar as permissões efetivas. A hipótese de exposição externa segue sem comprovação. Reavaliar se o isolamento mudar.

## 2. Consulta SQL de perfil

**Contexto.** Aplicação didática própria, sem rede, com SQLite em memória e nomes inventados. O problema de projeto é misturar texto fornecido pela pessoa com a instrução SQL. Isso pode mudar a interpretação da consulta e comprometer confidencialidade e integridade. Não ocorreu um incidente.

**Correção.** Em app.py o texto da consulta permanece fixo e o valor segue separado para o driver. O nome O'Neil deve retornar TI sem exigir manipulação de aspas. Um nome inexistente deve retornar None. A verificação automatizada também confere os dois argumentos recebidos pelo driver.

**Classificação residual.** Impacto baixo (1) pelos registros descartáveis. Probabilidade baixa (1) no cenário isolado e parametrizado. Severidade baixa (1). A conclusão vale apenas para essa busca. Autenticação e autorização não foram avaliadas. Não há evidência para atribuir uma técnica MITRE ATT&CK a um incidente real.
