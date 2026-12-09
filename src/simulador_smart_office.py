
from datetime import datetime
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
    if dias <= 0:
        raise ValueError("A duração precisa ser maior que zero.")

    if intervalo <= 0:
        raise ValueError("O intervalo precisa ser maior que zero.")

    minutos_por_dia = 24 * 60

    if minutos_por_dia % intervalo != 0:
        raise ValueError(
            "O intervalo precisa dividir exatamente um dia."
        )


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
    horario_comercial = (
        horario.weekday() < 5
        and 8 <= horario.hour < 18
    )

    if horario_comercial:
        return int(rng.choice([0, 1], p=[0.3, 0.7]))

    return int(rng.choice([0, 1], p=[0.9, 0.1]))


def gerar_dados(
    data_inicial,
    dias,
    intervalo,
    seed=None
):
    validar_configuracoes(dias, intervalo)

    rng = np.random.default_rng(seed)

    quantidade_registros = (
        dias * 24 * 60 // intervalo
    )

    horarios = pd.date_range(
        start=data_inicial,
        periods=quantidade_registros,
        freq=f"{intervalo}min"
    )

    dados = []

    for horario in horarios:
        dados.append({
            "timestamp": horario,
            "sensor_id": "sensor_temp",
            "valor": simular_temperatura(horario, rng)
        })

        dados.append({
            "timestamp": horario,
            "sensor_id": "sensor_lux",
            "valor": simular_luminosidade(horario, rng)
        })

        dados.append({
            "timestamp": horario,
            "sensor_id": "sensor_ocupacao",
            "valor": simular_ocupacao(horario, rng)
        })

    return pd.DataFrame(dados)


def salvar_dados(df, arquivo):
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
            seed=None
        )

        salvar_dados(dados, ARQUIVO_SAIDA)

    except (ValueError, OSError) as erro:
        print(f"Erro ao executar a simulação: {erro}")


if __name__ == "__main__":
    main()
