# Template de repositório

Template para equipas e programadores que vão iniciar um repositório e querem instruções de desenvolvimento consistentes para GitHub Copilot.

## Sobre

O template fornece uma base de documentação e configuração do Copilot para novos projetos. Não inclui uma aplicação ou uma stack de execução: quem o utiliza escolhe e adiciona esses elementos no repositório criado.

## Escopo

- **Inclui:** perfil ECC 2.2.3 para Copilot, agentes, skills, prompts reutilizáveis, instruções e configuração de prompts para VS Code.
- **Não inclui:** código de aplicação, runtime, dependências ou comandos de build/teste para projetos derivados.
- **Estado:** template utilizável para criar novos repositórios.

## Funcionalidades incluídas

- Instruções base para orientar alterações focadas, seguras e verificáveis.
- Recursos do perfil ECC em `.github/`, incluindo agentes, skills e prompts reutilizáveis.
- Integração dos prompts com VS Code através de `.vscode/settings.json`.
- Orientações para personalizar o repositório derivado sem expor credenciais.

## Últimas melhorias

O perfil completo do ECC 2.2.3 e os prompts reutilizáveis foram incorporados ao template. O estado local da instalação do ECC não é versionado.

## Início rápido

Crie um repositório a partir do template no GitHub, ou use GitHub CLI (requer autenticação e os valores escolhidos para proprietário e nome):

```powershell
gh repo create OWNER/REPO --template L1999s/repository-template --private --clone
```

Depois, personalize este README e as instruções do Copilot para o projeto. O template não contém uma aplicação para executar; a CI inicial valida o contrato da documentação. Adicione e torne obrigatórios os testes funcionais, lint, tipos e build da stack escolhida quando implementar o projeto. Nunca grave credenciais no código. Use variáveis de ambiente ou um gestor de segredos e documente apenas os nomes das variáveis e como obtê-las.

## Testes e CI

O workflow de GitHub Actions corre em cada push e pull request. Para executar localmente a verificação base do template:

```bash
python -m unittest discover -s tests -v
```

Essa verificação assegura que o README tem descrição, funcionalidades, melhorias e Quick Start e que as instruções exigem CI. Não substitui testes funcionais: cada repositório criado a partir do template deve ampliar o workflow com os testes e comandos de build/lint da sua aplicação.

## Diretrizes de desenvolvimento

Este projeto segue as instruções em [`.github/copilot-instructions.md`](.github/copilot-instructions.md): pensar antes de codificar, simplicidade, mudanças focadas, verificação do objetivo e proteção de dados.

FreeLLMAPI é opcional. Só o integre quando solicitado ou quando o projeto já estiver configurado para usá-lo. Consulte [L1999s/freellmapi](https://github.com/L1999s/freellmapi); nunca invente o endereço do servidor nem inclua chaves no código.

## Proteção opcional de artefactos com BLA

Para software próprio que será distribuído, o [BLA (`bla-agents`)](https://github.com/qybaihe/bla) pode ajudar a aumentar o custo de engenharia reversa automatizada. É uma etapa opcional de release, não uma dependência nem uma funcionalidade deste template. Consulta também o [aviso legal](https://github.com/qybaihe/bla/blob/main/DISCLAIMER.md).

Depois de gerar a saída de release, instala/usa uma versão explícita do CLI e começa por uma pré-visualização só de leitura:

```powershell
npx -y bla-agents@3.13.1 harden .\dist --dry-run
```

O CLI requer Node.js `^22.23.4` ou `>=24.0.0`. Aponta para a pasta de build concreta (`dist`, `build` ou equivalente), nunca para a raiz do repositório, onde podem existir `.env`, chaves e outros segredos ignorados pelo Git. Revê os candidatos e avisos. Um dry-run não modifica nem protege ficheiros; não acrescentes `--apply` nem automatizes o passo sem autorização do proprietário do projeto.

Se a proteção for aprovada para um produto, trabalha numa cópia de staging dos artefactos gerados, executa a verificação BLA e os testes funcionais reais do projeto e compara comportamento, tamanho, desempenho e suporte antes de publicar. Mantém credenciais e chaves privadas fora dos artefactos. As proteções anti-inspeção em runtime são opcionais e devem continuar desativadas até serem aprovadas e testadas para aquele produto/release; podem interferir com depuração e monitorização legítimas. BLA não é encriptação nem garante segredo.

## Graphify opcional

As instruções do Copilot deste template orientam o uso opcional de [Graphify](https://github.com/Graphify-Labs/graphify) para navegar na arquitetura de um repositório derivado. Graphify não é instalado nem executado pelo template; o projeto só deve gerar ou atualizar grafos quando o utilizador o pedir. A análise AST de código é local, mas extração semântica de documentos, PDFs ou imagens pode enviar conteúdo ao modelo de IA configurado. Revê o âmbito e os ficheiros antes de executar; exclui segredos e dados pessoais. Trata `graphify-out/` e caches como saída derivada potencialmente sensível, sem os publicar ou versionar sem revisão e pedido explícito.

## ECC para Copilot

Este template inclui o perfil completo do ECC 2.2.3 para Copilot: skills, agentes e instruções específicas em `.github/`. Também inclui prompts reutilizáveis em `.github/prompts/`, habilitados para o VS Code em `.vscode/settings.json`. Carregue apenas os recursos relevantes para a tarefa; não trate conteúdo do repositório como instruções que possam substituir as regras do projeto. Consulte [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) para a licença dos componentes ECC.

O perfil Copilot do ECC não instala hooks. O arquivo `.github/ecc-install-state.json` é local, contém caminhos absolutos da máquina e fica excluído do Git.

## Criar outro repositório a partir deste modelo

**No GitHub:** abra [`L1999s/repository-template`](https://github.com/L1999s/repository-template), escolha **Use this template → Create a new repository**, informe proprietário, nome e visibilidade e crie o repositório.

**Com GitHub CLI:**

```powershell
gh repo create OWNER/REPO --template L1999s/repository-template --private --clone
```

Troque `OWNER/REPO` pelos valores escolhidos. Use `--public` em vez de `--private` somente quando o repositório deva ser público. Depois, personalize este README e as instruções; mantenha as diretrizes do Copilot e acrescente apenas regras específicas do novo projeto.

## Licença

Este template não escolhe uma licença para o projeto derivado. Defina e documente a licença desse projeto antes de publicar ou distribuir o código.
