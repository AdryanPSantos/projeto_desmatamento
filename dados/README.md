# Dados para conferência do ambiente

O arquivo processados/series_mt_long.csv foi copiado sem alterações do resultado
de mesmo nome da pasta analises_complementares_RBClima_2026-06-16. É um dado
processado, não a fonte bruta. Nesta etapa, serve apenas para verificar leitura.

Contém 3.243 linhas, 141 municípios, anos de 2000 a 2022 e sete colunas:
id_municipio, ano, desmatado, area_total, vegetacao_natural, desmatado_rel,
id_municipio_nome. O identificador deve ser lido como texto. desmatado_rel é a
razão desmatado/area_total. A definição e a unidade das medidas de área devem
ser confirmadas antes das análises futuras. O período difere do manuscrito.

## Restaurar depois de clonar

Copie dados/processados/series_mt_long.csv do pacote entregue pelo orientador
para a mesma posição na cópia clonada. Não há download automático.
Confira no PowerShell:

```powershell
Get-FileHash dados/processados/series_mt_long.csv -Algorithm SHA256
```

Compare com manifesto.json. O .gitignore exclui esse CSV do GitHub. Preserve
README e manifesto no repositório; não retire a exclusão sem definir as
condições de distribuição. dados/brutos/ está reservada para etapas futuras.
