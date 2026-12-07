# Git e GitHub nesta etapa

Git mantém o histórico local. GitHub hospeda uma cópia e permite revisar mudanças.
Cada integrante usa sua própria conta. Uma pessoa cria um repositório vazio
chamado desmatamento-python, com visibilidade definida com o orientador, sem
marcar criação automática de README, licença ou .gitignore.

## Primeiro envio pelo responsável

Dentro de projeto_desmatamento:

```powershell
git init
git config user.name "SEU NOME"
git config user.email "SEU EMAIL VERIFICADO"
git branch -M main
git status
git add README.md requirements.txt environment.yml .gitignore
git add dados notebooks src app docs
git add requirements-lock.txt
git diff --cached --stat
git diff --cached
git commit -m "Prepara ambiente e estrutura do projeto"
git remote add origin https://github.com/USUARIO/desmatamento-python.git
git push -u origin main
```

Gere requirements-lock.txt antes de adicioná-lo. Substitua USUARIO pelo dono do
repositório. A configuração de nome/email acima vale só para esta cópia. Para
HTTPS, o Git Credential Manager pode abrir o navegador. Não inclua tokens em
URLs. A senha comum da conta não é senha de operações Git. Confira o envio.

O responsável convida os colegas pelo GitHub; todos aceitam seus convites.

## Os colegas clonam

Em uma pasta que ainda não tenha uma cópia com esse nome:

```powershell
git clone https://github.com/USUARIO/desmatamento-python.git
cd desmatamento-python
```

Configure também a autoria em cada cópia clonada; a configuração do responsável
não acompanha o clone:

```powershell
git config user.name "SEU NOME"
git config user.email "SEU EMAIL VERIFICADO"
```

Não execute git init novamente na cópia clonada. Restaure o CSV pelo pacote
autorizado; crie seu próprio ambiente seguindo o README.

## Uma contribuição pequena

Substitua SEU-USUARIO por seu nome de usuário GitHub no nome da branch, para
não misturar as contribuições dos colegas. Se a branch já existir, use outro
nome descritivo. Comece com a cópia sem alterações pendentes:

```powershell
git switch main
git pull --ff-only
git switch -c docs/SEU-USUARIO-melhora-readme
```

Melhore uma instrução no README; depois:

```powershell
git diff
git add README.md
git commit -m "Esclarece a instalação do ambiente"
git push -u origin docs/SEU-USUARIO-melhora-readme
```

No GitHub, abra Compare & pull request (ou Pull requests > New pull request),
com base main e compare apontando para sua branch. Um pull request é um pedido
de revisão e integração das alterações. Descreva a mudança e peça revisão.
Após integrar, volte a main e atualize com git pull --ff-only. Não force o envio
para resolver divergências; preserve o trabalho e peça ajuda.

Se git diff abrir um visualizador de texto e você não conseguir digitar novos
comandos, pressione q para sair.

Git não registra pastas vazias: README e .gitkeep conservam a estrutura.
.gitignore não remove arquivos já rastreados. Sempre revise o commit e evite
editar o mesmo notebook simultaneamente.
