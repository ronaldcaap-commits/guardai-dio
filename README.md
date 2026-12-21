# GuardAI • mentor de segurança para o DIO Agent

Especialização didática compatível com a estrutura do [DIO Agent](https://github.com/digitalinnovationone/dio-agent). A ideia é explicar por que uma configuração tem riscos diferentes em uma máquina isolada e em um serviço público. Esta versão compacta traz instruções próprias para o mentor e um laboratório local.

## O que mudou

| Arquivo | Função |
|---|---|
| [AGENTS.md](AGENTS.md) | Registra a habilidade e seus critérios de uso |
| [Persona](agent/persona.md) | Orienta a conversa antes de qualquer sugestão |
| [Conhecimento](agent/knowledge/security-basics.md) | Define ameaça, vulnerabilidade, risco e propriedades de segurança |
| [Habilidade](skills/vulnerability-analysis/SKILL.md) | Estrutura a triagem, as perguntas e a escala de risco |
| [Guia](skills/vulnerability-analysis/README.md) | Estabelece os critérios de aceitação |
| [Cenários](casos.md) | Mostra dois casos e as respostas esperadas |

A melhoria escolhida é um formato de análise repetível com impacto, probabilidade, severidade e risco residual. Quando falta informação, o agente deve fazer perguntas antes de classificar o caso. A escala é didática e não substitui uma avaliação profissional.

## Usar com Hermes

Com o [Hermes](https://hermes-agent.nousresearch.com/docs/) instalado e configurado, abra um terminal na raiz deste repositório, onde está AGENTS.md. Execute `hermes` e peça que leia AGENTS.md e siga a habilidade indicada. Use o primeiro turno de casos.md e confira se a resposta solicita contexto. Só depois passe ao segundo turno. Para integrar a uma cópia existente do DIO Agent, preserve as instruções originais e incorpore a linha da tabela, a persona, a pasta da habilidade e o arquivo de conhecimento.

## Verificação local

O exemplo reduz o problema SQL a uma busca de perfil em memória, sem login real. Em Python 3.9 ou posterior, execute na raiz do projeto

```sh
python app.py
python -m unittest -v
```

Veja [resultados.txt](resultados.txt) e [test_app.py](test_app.py). Os testes verificam nomes, separação entre comando e parâmetro e presença da documentação. A execução no Hermes e o comportamento conversacional ainda precisam de validação manual. Não foram feitos testes de invasão.

Referência • [Consultas parametrizadas na OWASP](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
