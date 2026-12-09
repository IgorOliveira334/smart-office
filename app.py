
from pathlib import Path

import pandas as pd
import streamlit as st


PASTA_PROJETO = Path(__file__).resolve().parent
ARQUIVO_DADOS = PASTA_PROJETO / "data" / "smart_office_data.csv"
ARQUIVO_CSS = PASTA_PROJETO / "style.css"


st.set_page_config(
    page_title="Smart Office Dashboard",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)


def carregar_css():
    if ARQUIVO_CSS.exists():
        with open(ARQUIVO_CSS, encoding="utf-8") as arquivo:
            st.markdown(
                f"<style>{arquivo.read()}</style>",
                unsafe_allow_html=True
            )


@st.cache_data
def carregar_dados():
    if not ARQUIVO_DADOS.exists():
        raise FileNotFoundError("Arquivo de dados não encontrado.")

    dados = pd.read_csv(
        ARQUIVO_DADOS,
        parse_dates=["timestamp"]
    )

    colunas_obrigatorias = {"timestamp", "sensor_id", "valor"}

    if not colunas_obrigatorias.issubset(dados.columns):
        raise ValueError("O arquivo CSV não possui todas as colunas necessárias.")

    dados["valor"] = pd.to_numeric(
        dados["valor"],
        errors="raise"
    )

    return dados


def filtrar_sensor(dados, sensor):
    return dados[dados["sensor_id"] == sensor].copy()


def main():
    carregar_css()

    st.title("🏢 Smart Office")
    st.subheader("Painel de monitoramento inteligente")
    st.caption(
        "Acompanhe os indicadores e os dados simulados "
        "dos sensores do escritório."
    )

    try:
        dados = carregar_dados()

    except (FileNotFoundError, ValueError) as erro:
        st.error(f"Não foi possível carregar os dados: {erro}")
        return

    if dados.empty:
        st.warning("O arquivo de dados não possui medições.")
        return

    temperatura = filtrar_sensor(dados, "sensor_temp")
    luminosidade = filtrar_sensor(dados, "sensor_lux")
    ocupacao = filtrar_sensor(dados, "sensor_ocupacao")

    if temperatura.empty or luminosidade.empty or ocupacao.empty:
        st.error("Não foram encontrados dados para todos os sensores.")
        return

    st.sidebar.title("⚙️ Configurações")
    st.sidebar.subheader("Filtros do dashboard")

    data_inicial = dados["timestamp"].min().date()
    data_final = dados["timestamp"].max().date()

    periodo = st.sidebar.date_input(
        "Selecione o período",
        value=(data_inicial, data_final),
        min_value=data_inicial,
        max_value=data_final
    )

    if not isinstance(periodo, (tuple, list)) or len(periodo) != 2:
        st.info("Selecione uma data inicial e uma data final.")
        return

    inicio, fim = periodo

    if inicio > fim:
        st.warning("A data inicial não pode ser posterior à data final.")
        return

    def filtrar_periodo(df):
        return df[
            (df["timestamp"].dt.date >= inicio)
            & (df["timestamp"].dt.date <= fim)
        ].copy()

    temperatura = filtrar_periodo(temperatura)
    luminosidade = filtrar_periodo(luminosidade)
    ocupacao = filtrar_periodo(ocupacao)

    dados_filtrados = filtrar_periodo(dados)

    if temperatura.empty or luminosidade.empty or ocupacao.empty:
        st.warning("Não existem medições no período selecionado.")
        return

    media_temperatura = temperatura["valor"].mean()
    media_luminosidade = luminosidade["valor"].mean()
    percentual_ocupacao = ocupacao["valor"].mean() * 100

    st.markdown("---")
    st.header("📊 Indicadores gerais")

    coluna1, coluna2, coluna3 = st.columns(3)

    coluna1.metric(
        label="🌡️ Temperatura média",
        value=f"{media_temperatura:.2f} °C"
    )

    coluna2.metric(
        label="☀️ Luminosidade média",
        value=f"{media_luminosidade:.2f} lux"
    )

    coluna3.metric(
        label="👥 Ocupação média",
        value=f"{percentual_ocupacao:.2f}%"
    )

    st.markdown("---")
    st.header("📈 Monitoramento dos sensores")

    coluna1, coluna2 = st.columns(2)

    with coluna1:
        st.subheader("🌡️ Temperatura")

        grafico_temperatura = temperatura.set_index("timestamp")

        st.line_chart(
            grafico_temperatura["valor"],
            x_label="Data e horário",
            y_label="Temperatura (°C)"
        )

    with coluna2:
        st.subheader("☀️ Luminosidade")

        grafico_luminosidade = luminosidade.set_index("timestamp")

        st.line_chart(
            grafico_luminosidade["valor"],
            x_label="Data e horário",
            y_label="Luminosidade (lux)"
        )

    st.subheader("👥 Ocupação do escritório")

    grafico_ocupacao = ocupacao.set_index("timestamp")

    st.line_chart(
        grafico_ocupacao["valor"],
        x_label="Data e horário",
        y_label="Ocupação (0 = vazio, 1 = ocupado)"
    )

    st.markdown("---")
    st.header("📋 Dados dos sensores")

    mostrar_tabela = st.checkbox("Mostrar tabela de medições")

    if mostrar_tabela:
        st.dataframe(
            dados_filtrados.sort_values("timestamp"),
            use_container_width=True,
            hide_index=True
        )

    st.download_button(
        label="📥 Baixar dados filtrados em CSV",
        data=dados_filtrados.to_csv(index=False).encode("utf-8"),
        file_name="smart_office_dados.csv",
        mime="text/csv"
    )

    st.sidebar.markdown("---")
    st.sidebar.caption("Smart Office | Versão 2.0")

    st.caption(
        "Smart Office — Projeto educacional de monitoramento "
        "com dados simulados. Não representa sensores reais."
    )


if __name__ == "__main__":
    main()
