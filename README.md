# 📊 Análise de Dados Públicos

Uma aplicação web simples e interativa para análise e visualização de dados públicos usando Python e Streamlit.

## 📋 Descrição

Este projeto oferece uma interface web intuitiva para carregar, analisar e visualizar dados públicos em formato CSV. Com apenas alguns cliques, você pode explorar seus dados através de gráficos interativos e análises estatísticas.

## ✨ Funcionalidades

- 📁 **Upload de Arquivos CSV**: Carregue facilmente seus dados através da interface web
- 📊 **Visualização de Dados**: Visualize os primeiros registros do dataset em formato de tabela
- 📈 **Gráficos Interativos**: Crie diferentes tipos de visualizações:
  - Gráfico de Barras
  - Gráfico de Linhas
  - Gráfico de Pizza
  - Gráfico de Dispersão
- 📊 **Estatísticas Descritivas**: Obtenha análises estatísticas automáticas (média, mediana, desvio padrão, etc.)
- 💾 **Download de Dados**: Baixe os dados processados em formato CSV
- 📋 **Informações do Dataset**: Visualize métricas básicas como total de linhas, colunas e valores nulos

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**: Linguagem de programação
- **Streamlit**: Framework para criação de aplicações web
- **Pandas**: Biblioteca para manipulação e análise de dados
- **Plotly**: Biblioteca para criação de gráficos interativos

## 📦 Requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes Python)

## 🚀 Instalação

### 1. Clone ou baixe este repositório

```bash
git clone <url-do-repositorio>
cd "Analise de Dados Publicos"
```

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

Ou instale manualmente:

```bash
pip install streamlit pandas plotly
```

## 💻 Como Usar

### 1. Execute a aplicação

```bash
streamlit run app.py
```

### 2. Acesse no navegador

A aplicação abrirá automaticamente em `http://localhost:8501`

### 3. Carregue seus dados

1. Clique em "Browse files" na barra lateral
2. Selecione um arquivo CSV
3. Explore os dados e crie visualizações!

## 📖 Guia de Uso

### Carregando Dados

- O arquivo deve estar em formato **CSV**
- O arquivo será carregado automaticamente após a seleção
- Você verá informações básicas sobre o dataset

### Criando Gráficos

1. Selecione o tipo de gráfico desejado no menu suspenso
2. Escolha as colunas apropriadas:
   - **Gráfico de Barras**: Requer uma coluna categórica (texto) no eixo X e uma numérica no eixo Y
   - **Gráfico de Linhas**: Requer duas colunas numéricas
   - **Gráfico de Dispersão**: Requer duas colunas numéricas
   - **Gráfico de Pizza**: Requer uma coluna categórica (texto)

### Visualizando Estatísticas

- Selecione uma coluna numérica no menu
- Visualize estatísticas descritivas automaticamente calculadas

### Fazendo Download

- Clique no botão "Baixar dados como CSV"
- Os dados serão baixados em formato CSV

## 📁 Estrutura do Projeto

```
Analise de Dados Publicos/
│
├── app.py                 # Aplicação principal Streamlit
├── requirements.txt       # Dependências do projeto
├── README.md             # Este arquivo
│
└── data/                 # Pasta para armazenar dados (opcional)
    └── raw/              # Dados brutos
```

## 🎯 Exemplos de Uso

### Exemplo 1: Análise de Dados Demográficos

Carregue um CSV com dados populacionais e crie gráficos de barras para comparar populações por cidade.

### Exemplo 2: Análise de Dados Financeiros

Visualize tendências temporais usando gráficos de linha para analisar evolução de valores ao longo do tempo.

### Exemplo 3: Análise de Distribuição

Use gráficos de pizza para visualizar a distribuição de categorias em seus dados.

## 📝 Formato de Dados Suportado

- **Formato**: CSV (Comma-Separated Values)
- **Encoding**: UTF-8 ou Latin-1
- **Delimitador**: Vírgula (,)

## 🔧 Solução de Problemas

### Erro: "streamlit não é reconhecido"

**Solução**: Instale o Streamlit usando:
```bash
pip install streamlit
```

### Erro: "ModuleNotFoundError"

**Solução**: Instale todas as dependências:
```bash
pip install -r requirements.txt
```

### Arquivo CSV não carrega

**Verifique**:
- O arquivo está em formato CSV válido
- O arquivo não está corrompido
- O encoding do arquivo (tente salvar como UTF-8)

## 📚 Recursos Adicionais

- [Documentação do Streamlit](https://docs.streamlit.io/)
- [Documentação do Pandas](https://pandas.pydata.org/docs/)
- [Documentação do Plotly](https://plotly.com/python/)

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:
- Reportar bugs
- Sugerir novas funcionalidades
- Enviar pull requests

## 📄 Licença

Este projeto é de código aberto e está disponível para uso livre.

## 👤 Autor

Desenvolvido como parte do portfólio de projetos de análise de dados.

---

**Desenvolvido com ❤️ usando Streamlit**
