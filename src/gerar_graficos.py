from pathlib import Path
import math

import matplotlib.pyplot as plt
import pandas as pd

from src.analise import gerar_resumo_diario


PASTA_PROJETO = Path(__file__).resolve().parent.parent
ARQUIVO_DADOS = PASTA_PROJETO / "data" / "smart_office_data.csv"
PASTA_GRAFICOS = PASTA_PROJETO / "graficos"

COLUNAS_OBRIGATORIAS = {"timestamp", "sensor_id", "valor"}
LIMITES_SENSORES = {
    "sensor_temp": (16, 32),
    "sensor_lux": (0, 1000),
    "sensor_ocupacao": (0, 1),
}


def carregar_dados():
    if not ARQUIVO_DADOS.exists():
        raise FileNotFoundError(f"Arquivo CSV não encontrado: {ARQUIVO_DADOS}")

    dados = pd.read_csv(ARQUIVO_DADOS)

    if not COLUNAS_OBRIGATORIAS.issubset(dados.columns):
        raise ValueError(
            "O CSV precisa conter as colunas: timestamp, sensor_id e valor."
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
                f"Valores fora do intervalo permitido para {sensor}: "
                f"{minimo} a {maximo}."
            )

    if dados.duplicated(subset=["timestamp", "sensor_id"]).any():
        raise ValueError("O CSV contém medições duplicadas para o mesmo sensor e horário.")

    return dados.sort_values("timestamp").reset_index(drop=True)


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


def gerar_grafico_diario(resumo, coluna, titulo, eixo_y, arquivo, cor):
    dados = resumo.dropna(subset=[coluna])
    if dados.empty:
        print(f"Gráfico ignorado: não há dados para {arquivo}.")
        return

    figura, eixo = plt.subplots(figsize=(12, 6))
    try:
        eixo.plot(
            dados["data"],
            dados[coluna],
            color=cor,
            marker="o",
            linewidth=2,
        )
        eixo.set_title(titulo)
        eixo.set_xlabel("Dia")
        eixo.set_ylabel(eixo_y)
        eixo.grid(True, alpha=0.3)
        figura.autofmt_xdate()
        figura.tight_layout()
        figura.savefig(PASTA_GRAFICOS / arquivo, dpi=150)
    finally:
        plt.close(figura)

    print(f"Gráfico criado: {arquivo}")


def gerar_indicadores(temperatura, luminosidade, ocupacao, dados):
    luminosidade_diurna = luminosidade.loc[luminosidade["valor"] > 0, "valor"]

    indicadores = pd.DataFrame({
        "indicador": [
            "Temperatura média (°C)",
            "Temperatura máxima (°C)",
            "Temperatura mínima (°C)",
            "Luminosidade média diurna (lux)",
            "Ocupação (%)",
            "Total de medições",
        ],
        "valor": [
            round(temperatura["valor"].mean(), 2),
            round(temperatura["valor"].max(), 2),
            round(temperatura["valor"].min(), 2),
            round(luminosidade_diurna.mean(), 2) if not luminosidade_diurna.empty else 0,
            round(ocupacao["valor"].mean() * 100, 2),
            len(dados),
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

    resumo = gerar_resumo_diario(dados)
    resumo.to_csv(PASTA_GRAFICOS / "resumo_diario.csv", index=False)

    gerar_grafico_diario(
        resumo,
        "temperatura_media",
        "Temperatura média por dia",
        "Temperatura (°C)",
        "temperatura_diaria.png",
        "darkred",
    )
    gerar_grafico_diario(
        resumo,
        "ocupacao_percentual",
        "Ocupação média por dia",
        "Ocupação (%)",
        "ocupacao_diaria.png",
        "darkgreen",
    )

    gerar_indicadores(temperatura, luminosidade, ocupacao, dados)
    print("\nDashboard e relatórios gerados com sucesso!")


if __name__ == "__main__":
    gerar_dashboard()
