import streamlit as st
import pandas as pd
import plotly.express as px


st.set_page_config(
    page_title="Análise de Dados Publicos", page_icon=":bar_chart:", layout="wide"
)
st.title("📊Análise de Dados Publicos")
st.sidebar.header("📁 Carregar Dados")
uploaded_file = st.sidebar.file_uploader("Carregar CSV", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    # INFORMAÇÕES BÁSICAS DO DATASET
    st.header("📋 Informações do Dataset")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total de Linhas", len(df))
    with col2:
        st.metric("Total de Colunas", len(df.columns))
    with col3:
        st.metric("Valores Nulos", df.isnull().sum().sum())
    # VISUALIZAÇÃO DE DADOS

    st.header("📊 Visualizar Dados")
    st.dataframe(df.head(20))
    # criaçao de gráficos
    st.header("📈 Criar Gráfico")
    col1, col2 = st.columns(2)
    with col1:
        tipo_grafico = st.selectbox(
            "Selecione o tipo de gráfico",
            [
                "Gráfico de Barras",
                "Gráfico de Linhas",
                "Gráfico de Pizza",
                "Gráfico de Dispersão",
            ],
        )

    # identificação de tipo de colunas
    colunas_numericas = df.select_dtypes(include=["float64", "int64"]).columns.tolist()
    colunas_categoricas = df.select_dtypes(include=["object"]).columns.tolist()
    # grafico de barras
    if tipo_grafico == "Gráfico de Barras":
        if len(colunas_categoricas) > 0 and len(colunas_numericas) > 0:
            x_col = st.selectbox("Eixo X (categórica):", colunas_categoricas)
            y_col = st.selectbox("Eixo Y (numérica):", colunas_numericas)
            fig = px.bar(df, x=x_col, y=y_col, title=f"{y_col} por {x_col}")
            st.plotly_chart(fig, use_container_width=True)

    # grafico de linha
    elif tipo_grafico == "Gráfico de Linhas":
        if len(colunas_numericas) >= 2:
            x_col = st.selectbox("Eixo X:", colunas_numericas)
            y_col = st.selectbox("Eixo Y:", colunas_numericas)
            fig = px.line(df, x=x_col, y=y_col, title=f"{y_col} vs {x_col}")
            st.plotly_chart(fig, use_container_width=True)

        # grafico de dispersão
    elif tipo_grafico == "Gráfico de Dispersão":
        if len(colunas_numericas) >= 2:
            x_col = st.selectbox("Eixo X:", colunas_numericas)
            y_col = st.selectbox("Eixo Y:", colunas_numericas)
            fig = px.scatter(df, x=x_col, y=y_col, title=f"{y_col} vs {x_col}")
            st.plotly_chart(fig, use_container_width=True)
    # grafico de pizza
    elif tipo_grafico == "Gráfico de Pizza":
        if len(colunas_categoricas) > 0:
            col = st.selectbox("Coluna:", colunas_categoricas)
            contagem = df[col].value_counts()
            fig = px.pie(
                values=contagem.values,
                names=contagem.index,
                title=f"Distribuição de {col}",
            )
            st.plotly_chart(fig, use_container_width=True)
    # estatisticas descritivas
    st.header("📊 Estatisticas")
    if len(colunas_numericas) > 0:
        col_selecionada = st.selectbox(
            "Selecione uma coluna numérica:", colunas_numericas
        )
        st.dataframe(df[col_selecionada].describe())

    # download dos dados
    st.header("💾 Download")
    csv = df.to_csv(index=False)
    st.download_button(
        label="Baixar dados como CSV",
        data=csv,
        file_name="dados_processados.csv",
        mime="text/csv",
    )
else:
    st.info(
        "👆 Por favor, faça upload de um arquivo CSV na barra lateral para começar!"
    )
    st.markdown(
        """
    ### 📝 Como usar:
    1. Clique em "Browse files" na barra lateral
    2. Selecione um arquivo CSV
    3. Explore os dados e crie visualizações!
    
    ### 💡 Dicas:
    - O arquivo deve estar em formato CSV
    - Colunas numéricas aparecerão para gráficos de linha/histograma
    - Colunas de texto aparecerão para gráficos de barras/pizza
    """
    )
