# Harness de Portfólio

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-0%20externas-10b981)
![Tests](https://img.shields.io/badge/Unittest-5%2F5%20passing-10b981)
![Offline](https://img.shields.io/badge/Execution-100%25%20offline-6366f1)

Um checklist local para deixar a entrega reproduzível. Não é um agente autônomo: não chama LLM, navegador, GitHub ou APIs. Não executa testes/código do projeto: o teste de prontidão é uma receita fixa, que lê somente `README.md` e `provenance.json` da pasta escolhida, no máximo `64 KiB` por arquivo. A suíte de testes do próprio harness é separada.

## Execução no terminal

![Saída do harness-portfolio e suíte de testes](docs/images/demo.png)

## Papéis

1. **Planejador:** combina escopo, entrada, demo, testes funcionais e limites.
2. **Construtor:** implementa, roda a suíte funcional por conta própria e documenta o resultado.
3. **Revisor:** roda o harness, confere a demo e a evidência; decide manualmente se publica.

## Como rodar (Python 3.9+, sem instalar pacotes)

```sh
python harness.py exemplo --approve-local
python -m unittest -v
```

A saída é Markdown no terminal; código de saída `0` se ambas as checagens passaram, `1` se falharam, `2` para uso inválido ou falta de autorização. Para salvar, redirecione para um **arquivo novo**, em uma pasta que você controla: `python harness.py exemplo --approve-local > evidencias.md`. No PowerShell, use `py -3` se `python` não estiver disponível.

Para testar outro projeto, crie as seções **Problema**, **Como rodar**, **Como testar** e **Limites** no `README.md`. Crie `provenance.json` com `{"kind":"synthetic","description":"Dados fictícios"}`; use `none` sem dados ou `public` com os campos `source`, `license` e `retrieved_on`. A checagem não verifica externamente essas declarações.

## Limites e segurança

Não lê segredos, não procura arquivos fora dos dois nomes, não roda comandos do projeto nem tem opção de publicar. Não recusa symlinks silenciosamente — rejeita links simbólicos e arquivos maiores que `64 KiB` explicitamente. Não use como sandbox de segurança ou em diretório modificado simultaneamente por outra pessoa. Um `OK` não valida direitos de uso, privacidade, conteúdo factual ou cobertura de testes.
