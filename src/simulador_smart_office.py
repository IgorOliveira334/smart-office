from datetime import datetime
from numbers import Integral
from pathlib import Path

import numpy as np
import pandas as pd


DATA_INICIAL = datetime(2026, 1, 1)
DURACAO_DIAS = 7
INTERVALO_MINUTOS = 15

ARQUIVO_SAIDA = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "smart_office_data.csv"
)


def validar_configuracoes(dias, intervalo):
    """Valida a duração e a frequência da simulação."""
    if isinstance(dias, bool) or not isinstance(dias, Integral) or dias <= 0:
        raise ValueError("A duração precisa ser um número inteiro maior que zero.")

    if (
        isinstance(intervalo, bool)
        or not isinstance(intervalo, Integral)
        or intervalo <= 0
    ):
        raise ValueError("O intervalo precisa ser um número inteiro maior que zero.")

    minutos_por_dia = 24 * 60

    if minutos_por_dia % intervalo != 0:
        raise ValueError("O intervalo precisa dividir exatamente um dia.")


def simular_temperatura(horario, rng):
    if 6 <= horario.hour < 19:
        temperatura = rng.normal(23, 1.5)
    else:
        temperatura = rng.normal(20, 1.0)

    return round(float(np.clip(temperatura, 16, 32)), 2)


def simular_luminosidade(horario, rng):
    if 6 <= horario.hour < 19:
        luminosidade = rng.normal(300, 50)
    else:
        luminosidade = 0

    return round(float(np.clip(luminosidade, 0, 1000)), 2)


def simular_ocupacao(horario, rng):
    horario_comercial = horario.weekday() < 5 and 8 <= horario.hour < 18

    if horario_comercial:
        return int(rng.choice([0, 1], p=[0.3, 0.7]))

    return int(rng.choice([0, 1], p=[0.9, 0.1]))


def gerar_dados(data_inicial, dias, intervalo, seed=None):
    validar_configuracoes(dias, intervalo)

    if not isinstance(data_inicial, (datetime, pd.Timestamp)):
        raise ValueError("A data inicial precisa ser um objeto datetime válido.")

    rng = np.random.default_rng(seed)
    quantidade_registros = dias * 24 * 60 // intervalo

    horarios = pd.date_range(
        start=data_inicial,
        periods=quantidade_registros,
        freq=f"{intervalo}min",
    )

    dados = []

    for horario in horarios:
        dados.extend([
            {
                "timestamp": horario,
                "sensor_id": "sensor_temp",
                "valor": simular_temperatura(horario, rng),
            },
            {
                "timestamp": horario,
                "sensor_id": "sensor_lux",
                "valor": simular_luminosidade(horario, rng),
            },
            {
                "timestamp": horario,
                "sensor_id": "sensor_ocupacao",
                "valor": simular_ocupacao(horario, rng),
            },
        ])

    return pd.DataFrame(dados, columns=["timestamp", "sensor_id", "valor"])


def salvar_dados(df, arquivo):
    """Cria a pasta de destino e salva as medições em CSV."""
    if not isinstance(df, pd.DataFrame):
        raise ValueError("Os dados precisam estar em um DataFrame do pandas.")

    colunas_esperadas = ["timestamp", "sensor_id", "valor"]
    if list(df.columns) != colunas_esperadas:
        raise ValueError(
            "O DataFrame precisa conter as colunas: "
            + ", ".join(colunas_esperadas)
        )

    arquivo = Path(arquivo)
    arquivo.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(arquivo, index=False)

    print("Simulação concluída!")
    print(f"Arquivo salvo em: {arquivo}")
    print(f"Total de medições: {len(df)}")


def main():
    try:
        dados = gerar_dados(
            data_inicial=DATA_INICIAL,
            dias=DURACAO_DIAS,
            intervalo=INTERVALO_MINUTOS,
            seed=None,
        )
        salvar_dados(dados, ARQUIVO_SAIDA)
    except (ValueError, OSError) as erro:
        print(f"Erro ao executar a simulação: {erro}")


if __name__ == "__main__":
    main()
