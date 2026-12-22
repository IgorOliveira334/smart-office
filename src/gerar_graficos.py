from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


PASTA_PROJETO = Path(__file__).resolve().parent.parent
ARQUIVO_DADOS = PASTA_PROJETO / "data" / "smart_office_data.csv"
PASTA_GRAFICOS = PASTA_PROJETO / "graficos"

COLUNAS_OBRIGATORIAS = {"timestamp", "sensor_id", "valor"}
SENSORES_ESPERADOS = {"sensor_temp", "sensor_lux", "sensor_ocupacao"}


def carregar_dados():
    if not ARQUIVO_DADOS.exists():
        raise FileNotFoundError(f"Arquivo CSV não encontrado: {ARQUIVO_DADOS}")

    dados = pd.read_csv(ARQUIVO_DADOS)

    if not COLUNAS_OBRIGATORIAS.issubset(dados.columns):
        raise ValueError(
            "O CSV precisa conter as colunas: timestamp, sensor_id e valor."
        )

    dados["timestamp"] = pd.to_datetime(dados["timestamp"], errors="coerce")
    dados["valor"] = pd.to_numeric(dados["valor"], errors="coerce")

    if dados[["timestamp", "sensor_id", "valor"]].isna().any().any():
        raise ValueError("O CSV contém datas, sensores ou valores vazios/inválidos.")

    if not dados["valor"].map(lambda valor: pd.notna(valor) and abs(valor) != float("inf")).all():
        raise ValueError("O CSV contém valores numéricos não finitos.")

    sensores_encontrados = set(dados["sensor_id"].unique())
    sensores_invalidos = sensores_encontrados - SENSORES_ESPERADOS
    if sensores_invalidos:
        raise ValueError(
            "O CSV contém identificadores de sensores desconhecidos: "
            + ", ".join(sorted(sensores_invalidos))
        )

    return dados.sort_values("timestamp")


def separar_dados(dados):
    return tuple(
        dados[dados["sensor_id"] == sensor].copy()
        for sensor in ("sensor_temp", "sensor_lux", "sensor_ocupacao")
    )


def gerar_grafico(dados, titulo, eixo_y, arquivo, cor):
    figura, eixo = plt.subplots(figsize=(12, 6))
    try:
        eixo.plot(
            dados["timestamp"],
            dados["valor"],
            color=cor,
            linewidth=1.5,
        )
        eixo.set_title(titulo)
        eixo.set_xlabel("Data e horário")
        eixo.set_ylabel(eixo_y)
        eixo.grid(True, alpha=0.3)
        figura.tight_layout()
        figura.savefig(PASTA_GRAFICOS / arquivo, dpi=150)
    finally:
        plt.close(figura)

    print(f"Gráfico criado: {arquivo}")


def gerar_indicadores(temperatura, luminosidade, ocupacao):
    indicadores = pd.DataFrame({
        "indicador": [
            "Temperatura média (°C)",
            "Luminosidade média (lux)",
            "Ocupação (%)",
        ],
        "valor": [
            round(temperatura["valor"].mean(), 2),
            round(luminosidade["valor"].mean(), 2),
            round(ocupacao["valor"].mean() * 100, 2),
        ],
    })

    arquivo = PASTA_GRAFICOS / "indicadores.csv"
    indicadores.to_csv(arquivo, index=False)

    print("\nIndicadores do Smart Office")
    print(indicadores.to_string(index=False))
    print(f"\nIndicadores salvos em: {arquivo}")


def gerar_dashboard():
    dados = carregar_dados()
    temperatura, luminosidade, ocupacao = separar_dados(dados)

    if any(sensor.empty for sensor in (temperatura, luminosidade, ocupacao)):
        raise ValueError("Um ou mais sensores não possuem dados.")

    PASTA_GRAFICOS.mkdir(parents=True, exist_ok=True)

    gerar_grafico(
        temperatura,
        "Temperatura do Smart Office",
        "Temperatura (°C)",
        "temperatura.png",
        "red",
    )
    gerar_grafico(
        luminosidade,
        "Luminosidade do Smart Office",
        "Luminosidade (lux)",
        "luminosidade.png",
        "orange",
    )
    gerar_grafico(
        ocupacao,
        "Ocupação do Smart Office",
        "Ocupação (0 = vazio, 1 = ocupado)",
        "ocupacao.png",
        "green",
    )
    gerar_indicadores(temperatura, luminosidade, ocupacao)
    print("\nDashboard gerado com sucesso!")


if __name__ == "__main__":
    gerar_dashboard()
