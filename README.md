# Projeto de desmatamento — preparação do ambiente

## Objetivo e estágio

Preparar um ambiente Python 3.12 e um repositório colaborativo para o futuro
desenvolvimento de uma aplicação de análise de desmatamento municipal.
A aplicação será desenvolvida como adaptação didática e incremental do trabalho em R.
Nesta etapa, a tarefa é instalar, conferir e documentar o ambiente. A modelagem
e a interface serão estudadas em etapas posteriores.

## Equipe

- Integrantes: Igor Becker Mendes, Adryan Phillip Juvenal dos Santos
- Orientador: Carlo Ralph De Musis
- Endereço do repositório: https://github.com/AdryanPSantos/projeto_desmatamento

## Instalação no Windows com venv

Copie esta pasta para o computador e abra o PowerShell dentro dela. Confirme
que `Get-Location` aponta para a pasta que contém este README.
No Explorador de Arquivos, abra essa pasta, clique na barra de endereço, digite
`powershell` e pressione Enter. Não copie os sinais de prompt `PS ...>` ou `>>>`.
Use um editor de texto, como o editor do JupyterLab, para editar arquivos .md;
não salve comandos como documentos do Word.

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
python src/verificar_ambiente.py
```

Se a ativação estiver bloqueada, substitua `python` por
`.\.venv\Scripts\python.exe` nos comandos seguintes à criação do ambiente.
Não é necessário alterar a política de segurança do computador.

As versões diretas estão fixadas em requirements.txt. As dependências indiretas
serão resolvidas pelo pip. O responsável gera o arquivo abaixo após a primeira
instalação. Quem clonou e já recebeu requirements-lock.txt deve usá-lo na
instalação, em vez de requirements.txt, e não sobrescrevê-lo automaticamente:

```powershell
python -m pip freeze | Set-Content -Encoding ascii requirements-lock.txt
```

O arquivo gerado registra a configuração daquele sistema. Não deve ser tratado
como garantia de compatibilidade entre plataformas. O colega que reproduzir a
mesma configuração pode instalar com `python -m pip install -r requirements-lock.txt`.
 
## Alternativa conda

No prompt conda, dentro da pasta do projeto:

```powershell
conda env create -f environment.yml
conda activate desmatamento-py312
python -m pip install -r requirements.txt
python -m pip check
python src/verificar_ambiente.py
```

Use conda ou venv, sem ativá-los simultaneamente. Para Linux/macOS, com Python
3.12 instalado, crie com `python3.12 -m venv .venv`, ative com
`source .venv/bin/activate` e prossiga com os comandos python. Registre e confira
as versões na plataforma usada; esta entrega foi conferida em Windows.

## Jupyter

```powershell
python -m ipykernel install --user --name desmatamento-etapa1 --display-name "Desmatamento etapa 1"
python -m jupyter lab
```

Abra notebooks/00_verificacao_ambiente.ipynb e selecione o kernel
Desmatamento etapa 1. Reinicie o kernel e execute todas as células. O notebook
confere Python, importações, origem e estrutura do CSV. Salve o resultado local;
antes de enviar ao GitHub, limpe as saídas com caminhos pessoais e dados reais.
No menu Kernel, use a opção de reiniciar e executar todas as células. Para limpar
as saídas, use Edit > Clear Outputs of All Cells (os nomes podem aparecer
traduzidos) e salve. Para encerrar o servidor, salve tudo e use Ctrl+C no terminal.

## Retomar em outro dia

Abra o terminal na mesma pasta e ative novamente o ambiente. Não recrie o venv
nem reinstale tudo a cada encontro:

```powershell
.\.venv\Scripts\Activate.ps1
python -m jupyter lab
```

Na opção conda, use `conda activate desmatamento-py312` antes de iniciar o Jupyter.

## Pastas

| Pasta | Função nesta etapa |
|---|---|
| dados/ | Documentação e cópia processada para conferir leitura |
| notebooks/ | Notebook inicial de verificação |
| src/ | Script que confere Python, ambiente e dependências |
| app/ | Espaço reservado para a interface futura |
| docs/ | Registro do ambiente, checklist e colaboração |

## Dados e Git

O CSV acompanha esta entrega local. Um clone do GitHub não o incluirá, porque
.gitignore impede seu envio automático. Para restaurá-lo, siga dados/README.md
e confira o hash de dados/manifesto.json. A equipe deve definir com o orientador
as condições de redistribuição antes de incluir dados ou materiais de origem.

Inicialize o Git nesta pasta, não na pasta que contém o guia. Siga
docs/colaboracao.md. Não envie .venv, credenciais, caches ou saídas pessoais.
Não há licença de redistribuição definida para os materiais originais.

## Critérios de conclusão

Python 3.12 e ambiente isolado conferidos; pip check sem conflitos; notebook
executado; README preenchido; repositório compartilhado; contribuição revisada;
colega consegue reconstruir o ambiente. Preencha docs/registro_ambiente.md e
docs/checklist_entrega.md. Dúvidas científicas ficam para as próximas etapas.

## Documentação oficial

- https://docs.python.org/3.12/library/venv.html
- https://www.python.org/downloads/
- https://jupyter.org/install
- https://git-scm.com/install/windows
- https://docs.github.com/en/get-started/start-your-journey/creating-an-account-on-github
- https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git
# projeto_desmatamento