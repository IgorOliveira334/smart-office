from pathlib import Path
import math

import pandas as pd
import streamlit as st

from src.analise import gerar_resumo_diario


PASTA_PROJETO = Path(__file__).resolve().parent
ARQUIVO_DADOS = PASTA_PROJETO / "data" / "smart_office_data.csv"
ARQUIVO_CSS = PASTA_PROJETO / "style.css"

COLUNAS_OBRIGATORIAS = {"timestamp", "sensor_id", "valor"}
LIMITES_SENSORES = {
    "sensor_temp": (16, 32),
    "sensor_lux": (0, 1000),
    "sensor_ocupacao": (0, 1),
}


st.set_page_config(
    page_title="Smart Office Dashboard",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded",
)


def carregar_css():
    if ARQUIVO_CSS.exists():
        with ARQUIVO_CSS.open(encoding="utf-8") as arquivo:
            st.markdown(f"<style>{arquivo.read()}</style>", unsafe_allow_html=True)


@st.cache_data(ttl=60)
def carregar_dados():
    if not ARQUIVO_DADOS.exists():
        raise FileNotFoundError(
            "Arquivo de dados não encontrado. Execute primeiro o simulador."
        )

    dados = pd.read_csv(ARQUIVO_DADOS)

    if not COLUNAS_OBRIGATORIAS.issubset(dados.columns):
        raise ValueError(
            "O CSV precisa conter as colunas timestamp, sensor_id e valor."
        )

    dados = dados[["timestamp", "sensor_id", "valor"]].copy()
    dados["timestamp"] = pd.to_datetime(dados["timestamp"], errors="coerce")
    dados["valor"] = pd.to_numeric(dados["valor"], errors="coerce")

    if dados.isna().any().any():
        raise ValueError("O CSV contém datas, sensores ou valores vazios/inválidos.")

    if not dados["valor"].map(lambda valor: math.isfinite(float(valor))).all():
        raise ValueError("O CSV contém valores numéricos não finitos.")

    sensores_invalidos = set(dados["sensor_id"].unique()) - set(LIMITES_SENSORES)
    if sensores_invalidos:
        raise ValueError(
            "O CSV contém sensores desconhecidos: "
            + ", ".join(sorted(sensores_invalidos))
        )

    for sensor, (minimo, maximo) in LIMITES_SENSORES.items():
        valores = dados.loc[dados["sensor_id"] == sensor, "valor"]
        if not valores.between(minimo, maximo).all():
            raise ValueError(
                f"Existem valores fora do intervalo permitido para {sensor} "
                f"({minimo} a {maximo})."
            )

    duplicados = dados.duplicated(subset=["timestamp", "sensor_id"])
    if duplicados.any():
        raise ValueError("O CSV contém medições duplicadas para o mesmo sensor e horário.")

    return dados.sort_values("timestamp").reset_index(drop=True)


def filtrar_sensor(dados, sensor):
    return dados[dados["sensor_id"] == sensor].copy()


def exibir_grafico(dados, titulo, eixo_y):
    st.subheader(titulo)
    serie = dados.set_index("timestamp")["valor"]
    st.line_chart(
        serie,
        x_label="Data e horário",
        y_label=eixo_y,
    )


def main():
    carregar_css()

    st.title("🏢 Smart Office")
    st.subheader("Painel de monitoramento inteligente")
    st.caption(
        "Acompanhe os indicadores e os dados simulados dos sensores do escritório."
    )

    st.sidebar.title("⚙️ Configurações")
    st.sidebar.subheader("Filtros do dashboard")

    if st.sidebar.button("🔄 Atualizar dados agora", use_container_width=True):
        carregar_dados.clear()
        st.rerun()

    try:
        dados = carregar_dados()
    except (
        FileNotFoundError,
        ValueError,
        pd.errors.ParserError,
        pd.errors.EmptyDataError,
    ) as erro:
        st.error(f"Não foi possível carregar os dados: {erro}")
        st.info("Confira o arquivo data/smart_office_data.csv ou execute o simulador.")
        return

    if dados.empty:
        st.warning("O arquivo de dados não possui medições.")
        return

    sensores = {
        "sensor_temp": "Temperatura",
        "sensor_lux": "Luminosidade",
        "sensor_ocupacao": "Ocupação",
    }
    dados_disponiveis = set(dados["sensor_id"].unique())
    sensores_ausentes = set(sensores) - dados_disponiveis
    if sensores_ausentes:
        st.error(
            "Não foram encontrados dados para todos os sensores: "
            + ", ".join(sensores[sensor] for sensor in sorted(sensores_ausentes))
        )
        return

    data_inicial = dados["timestamp"].min().date()
    data_final = dados["timestamp"].max().date()

    periodo = st.sidebar.date_input(
        "Selecione o período",
        value=(data_inicial, data_final),
        min_value=data_inicial,
        max_value=data_final,
    )

    if not isinstance(periodo, (tuple, list)) or len(periodo) != 2:
        st.info("Selecione uma data inicial e uma data final.")
        return

    inicio, fim = periodo
    if inicio > fim:
        st.warning("A data inicial não pode ser posterior à data final.")
        return

    dados_filtrados = dados[
        dados["timestamp"].dt.date.between(inicio, fim)
    ].copy()

    if dados_filtrados.empty:
        st.warning("Não existem medições no período selecionado.")
        return

    temperatura = filtrar_sensor(dados_filtrados, "sensor_temp")
    luminosidade = filtrar_sensor(dados_filtrados, "sensor_lux")
    ocupacao = filtrar_sensor(dados_filtrados, "sensor_ocupacao")

    if any(sensor.empty for sensor in (temperatura, luminosidade, ocupacao)):
        st.warning("Um ou mais sensores não possuem medições no período selecionado.")
        return

    media_temperatura = temperatura["valor"].mean()
    media_luminosidade = luminosidade["valor"].mean()
    percentual_ocupacao = ocupacao["valor"].mean() * 100

    coluna1, coluna2, coluna3 = st.columns(3)
    coluna1.metric("🌡️ Temperatura média", f"{media_temperatura:.2f} °C")
    coluna2.metric("☀️ Luminosidade média", f"{media_luminosidade:.2f} lux")
    coluna3.metric("👥 Ocupação média", f"{percentual_ocupacao:.2f}%")

    abas = st.tabs(["📊 Visão geral", "📅 Análise diária", "📋 Dados e exportação"])

    with abas[0]:
        st.header("Indicadores do período")
        coluna1, coluna2, coluna3 = st.columns(3)
        coluna1.metric("Temperatura máxima", f"{temperatura['valor'].max():.2f} °C")
        coluna2.metric("Temperatura mínima", f"{temperatura['valor'].min():.2f} °C")
        coluna3.metric("Total de medições", f"{len(dados_filtrados):,}".replace(",", "."))

        st.markdown("---")
        st.header("🚨 Alertas configuráveis")

        limite_temperatura = st.sidebar.number_input(
            "Temperatura máxima desejada (°C)",
            min_value=16.0,
            max_value=32.0,
            value=28.0,
            step=0.5,
        )
        limite_luminosidade = st.sidebar.number_input(
            "Luminosidade mínima desejada (lux)",
            min_value=0.0,
            max_value=1000.0,
            value=150.0,
            step=10.0,
        )

        alertas = []
        if temperatura["valor"].max() > limite_temperatura:
            alertas.append(
                f"A temperatura máxima ({temperatura['valor'].max():.2f} °C) "
                f"ultrapassou o limite de {limite_temperatura:.1f} °C."
            )

        luminosidade_diurna = luminosidade.loc[luminosidade["valor"] > 0, "valor"]
        if (
            not luminosidade_diurna.empty
            and luminosidade_diurna.mean() < limite_luminosidade
        ):
            alertas.append(
                f"A luminosidade média durante os períodos iluminados "
                f"({luminosidade_diurna.mean():.2f} lux) está abaixo de "
                f"{limite_luminosidade:.0f} lux."
            )

        if alertas:
            for alerta in alertas:
                st.warning(alerta)
        else:
            st.success("Nenhum limite configurado foi ultrapassado no período selecionado.")

        st.markdown("---")
        st.header("📈 Monitoramento dos sensores")
        exibir_grafico(temperatura, "🌡️ Temperatura", "Temperatura (°C)")
        exibir_grafico(luminosidade, "☀️ Luminosidade", "Luminosidade (lux)")
        exibir_grafico(
            ocupacao,
            "👥 Ocupação do escritório",
            "Ocupação (0 = vazio, 1 = ocupado)",
        )

    with abas[1]:
        st.header("📅 Comparativo por dia")
        resumo = gerar_resumo_diario(dados_filtrados)

        if resumo.empty:
            st.info("Não há dados suficientes para montar o resumo diário.")
        else:
            st.caption(
                "A luminosidade média considera somente leituras acima de zero, "
                "para não misturar períodos sem luz com os períodos iluminados."
            )
            st.dataframe(
                resumo.rename(columns={
                    "data": "Data",
                    "temperatura_media": "Temperatura média (°C)",
                    "temperatura_maxima": "Temperatura máxima (°C)",
                    "luminosidade_media_diurna": "Luminosidade diurna média (lux)",
                    "ocupacao_percentual": "Ocupação (%)",
                    "total_medicoes": "Medições",
                }),
                use_container_width=True,
                hide_index=True,
            )

            st.subheader("Tendência diária de temperatura")
            st.line_chart(
                resumo.set_index("data")[["temperatura_media", "temperatura_maxima"]],
                x_label="Dia",
                y_label="Temperatura (°C)",
            )

            st.subheader("Ocupação média por dia")
            st.bar_chart(
                resumo.set_index("data")["ocupacao_percentual"],
                x_label="Dia",
                y_label="Ocupação (%)",
            )

            st.download_button(
                "📥 Baixar resumo diário em CSV",
                data=resumo.to_csv(index=False).encode("utf-8-sig"),
                file_name="smart_office_resumo_diario.csv",
                mime="text/csv",
                use_container_width=True,
            )

    with abas[2]:
        st.header("📋 Histórico de medições")
        st.caption("Visualize e exporte os registros do período selecionado.")
        st.download_button(
            "📥 Baixar medições filtradas em CSV",
            data=dados_filtrados.to_csv(index=False).encode("utf-8-sig"),
            file_name="smart_office_dados.csv",
            mime="text/csv",
            use_container_width=True,
        )

        if st.checkbox("Mostrar tabela de medições"):
            st.dataframe(
                dados_filtrados.sort_values("timestamp"),
                use_container_width=True,
                hide_index=True,
            )

    st.sidebar.markdown("---")
    st.sidebar.caption("Smart Office | Versão 2.2")
    st.caption(
        "Smart Office — Projeto educacional de monitoramento com dados simulados. "
        "Não representa sensores reais."
    )


if __name__ == "__main__":
    main()
