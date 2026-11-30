# Dashboard de Vendas de Máquinas (demonstração)

Exemplo de dashboard comercial para acompanhar vendas de máquinas por mês, modelo, vendedor e estado, com uma página separada de distratos (cancelamentos).

**Todos os dados deste repositório são fictícios.** Clientes, vendedores, valores, datas e quantidades foram gerados aleatoriamente pelo script `gerar-dados-ficticios.py` e não representam vendas reais.

## O que tem no dashboard

- Valor total, máquinas vendidas e ticket médio.
- Gráfico de vendas por mês: clique num mês para filtrar todo o painel.
- Pizza de desempenho por modelo de máquina.
- Mapa de calor do Brasil por estado.
- Vendas por vendedor.
- Tabela de contratos com rolagem e exportação em CSV.
- Página de distratos com filtros e gráficos próprios.

## Como abrir

É uma página estática (HTML, CSS e JavaScript, sem dependências). Abra `index.html` no navegador ou publique pelo GitHub Pages.

Para gerar um novo conjunto de dados fictícios:

```
python gerar-dados-ficticios.py
```

## Fontes

Contornos dos estados: malha territorial do IBGE (servicodados.ibge.gov.br), qualidade mínima.
