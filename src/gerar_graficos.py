
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


PASTA_PROJETO = Path(__file__).resolve().parent.parent
ARQUIVO_DADOS = PASTA_PROJETO / "data" / "smart_office_data.csv"
PASTA_GRAFICOS = PASTA_PROJETO / "graficos"


def carregar_dados():
    if not ARQUIVO_DADOS.exists():
        raise FileNotFoundError("Arquivo CSV não encontrado.")

    dados = pd.read_csv(
        ARQUIVO_DADOS,
        parse_dates=["timestamp"]
    )

    dados["valor"] = pd.to_numeric(
        dados["valor"],
        errors="raise"
    )

    return dados


def separar_dados(dados):
    temperatura = dados[
        dados["sensor_id"] == "sensor_temp"
    ].copy()

    luminosidade = dados[
        dados["sensor_id"] == "sensor_lux"
    ].copy()

    ocupacao = dados[
        dados["sensor_id"] == "sensor_ocupacao"
    ].copy()

    return temperatura, luminosidade, ocupacao


def gerar_grafico( dados, titulo, eixo_y, arquivo, cor):
    plt.figure(figsize=(12, 6))

    plt.plot(
        dados["timestamp"],
        dados["valor"],
        color=cor,
        linewidth=1.5
    )

    plt.title(titulo)
    plt.xlabel("Data e horário")
    plt.ylabel(eixo_y)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.savefig(PASTA_GRAFICOS / arquivo, dpi=150)
    plt.close()

    print(f"Gráfico criado: {arquivo}")


def gerar_indicadores(temperatura, luminosidade, ocupacao):
    media_temperatura = temperatura["valor"].mean()
    media_luminosidade = luminosidade["valor"].mean()
    percentual_ocupacao = ocupacao["valor"].mean() * 100

    indicadores = pd.DataFrame({
        "indicador": [
            "Temperatura média (°C)",
            "Luminosidade média (lux)",
            "Ocupação (%)"
        ],
        "valor": [
            round(media_temperatura, 2),
            round(media_luminosidade, 2),
            round(percentual_ocupacao, 2)
        ]
    })

    arquivo = PASTA_GRAFICOS / "indicadores.csv"
    indicadores.to_csv(arquivo, index=False)

    print("\nIndicadores do Smart Office")
    print(indicadores.to_string(index=False))
    print(f"\nIndicadores salvos em: {arquivo}")


def gerar_dashboard():
    dados = carregar_dados()

    temperatura, luminosidade, ocupacao = separar_dados(dados)

    if temperatura.empty or luminosidade.empty or ocupacao.empty:
        raise ValueError("Um ou mais sensores não possuem dados.")

    PASTA_GRAFICOS.mkdir(parents=True, exist_ok=True)

    gerar_grafico(
        temperatura,
        "Temperatura do Smart Office",
        "Temperatura (°C)",
        "temperatura.png",
        "red"
    )

    gerar_grafico(
        luminosidade,
        "Luminosidade do Smart Office",
        "Luminosidade (lux)",
        "luminosidade.png",
        "orange"
    )

    gerar_grafico(
        ocupacao,
        "Ocupação do Smart Office",
        "Ocupação (0 = vazio, 1 = ocupado)",
        "ocupacao.png",
        "green"
    )

    gerar_indicadores(
        temperatura,
        luminosidade,
        ocupacao
    )

    print("\nDashboard gerado com sucesso!")


if __name__ == "__main__":
    gerar_dashboard()
