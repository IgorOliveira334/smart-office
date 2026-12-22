from __future__ import annotations

import pandas as pd


COLUNAS_OBRIGATORIAS = {"timestamp", "sensor_id", "valor"}
COLUNAS_RESUMO = [
    "data",
    "temperatura_media",
    "temperatura_maxima",
    "luminosidade_media_diurna",
    "ocupacao_percentual",
    "total_medicoes",
]


def gerar_resumo_diario(dados: pd.DataFrame) -> pd.DataFrame:
    """Calcula indicadores diários a partir das medições dos sensores."""
    if not isinstance(dados, pd.DataFrame):
        raise ValueError("Os dados precisam estar em um DataFrame do pandas.")

    if not COLUNAS_OBRIGATORIAS.issubset(dados.columns):
        raise ValueError("Os dados precisam conter timestamp, sensor_id e valor.")

    if dados.empty:
        return pd.DataFrame(columns=COLUNAS_RESUMO)

    base = dados[["timestamp", "sensor_id", "valor"]].copy()
    base["timestamp"] = pd.to_datetime(base["timestamp"], errors="coerce")
    base["valor"] = pd.to_numeric(base["valor"], errors="coerce")

    if base[["timestamp", "sensor_id", "valor"]].isna().any().any():
        raise ValueError("Existem datas, sensores ou valores inválidos.")

    base["data"] = base["timestamp"].dt.date

    temperatura = (
        base.loc[base["sensor_id"] == "sensor_temp"]
        .groupby("data")["valor"]
        .agg(temperatura_media="mean", temperatura_maxima="max")
    )

    luminosidade = (
        base.loc[
            (base["sensor_id"] == "sensor_lux") & (base["valor"] > 0)
        ]
        .groupby("data")["valor"]
        .mean()
        .rename("luminosidade_media_diurna")
    )

    ocupacao = (
        base.loc[base["sensor_id"] == "sensor_ocupacao"]
        .groupby("data")["valor"]
        .mean()
        .mul(100)
        .rename("ocupacao_percentual")
    )

    total = (
        base.groupby("data")
        .size()
        .rename("total_medicoes")
    )

    resumo = pd.concat(
        [temperatura, luminosidade, ocupacao, total],
        axis=1,
    ).reset_index()

    resumo["temperatura_media"] = resumo["temperatura_media"].round(2)
    resumo["temperatura_maxima"] = resumo["temperatura_maxima"].round(2)
    resumo["luminosidade_media_diurna"] = (
        resumo["luminosidade_media_diurna"].round(2)
    )
    resumo["ocupacao_percentual"] = resumo["ocupacao_percentual"].round(2)

    return resumo.reindex(columns=COLUNAS_RESUMO).sort_values("data").reset_index(drop=True)
