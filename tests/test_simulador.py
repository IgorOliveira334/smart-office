import tempfile
import unittest
from datetime import datetime
from pathlib import Path

import pandas as pd

from src.simulador_smart_office import (
    gerar_dados,
    salvar_dados,
    validar_configuracoes,
)


class SimuladorSmartOfficeTests(unittest.TestCase):
    def test_generates_three_sensor_rows_per_timestamp(self):
        data = gerar_dados(datetime(2026, 1, 1), dias=1, intervalo=60, seed=42)
        self.assertEqual(len(data), 24 * 3)
        self.assertEqual(data["timestamp"].nunique(), 24)
        self.assertEqual(
            data.groupby("sensor_id").size().to_dict(),
            {"sensor_temp": 24, "sensor_lux": 24, "sensor_ocupacao": 24},
        )

    def test_seed_makes_simulation_reproducible(self):
        kwargs = {
            "data_inicial": datetime(2026, 1, 1),
            "dias": 1,
            "intervalo": 30,
            "seed": 123,
        }
        self.assertTrue(gerar_dados(**kwargs).equals(gerar_dados(**kwargs)))

    def test_sensor_values_stay_within_expected_ranges(self):
        data = gerar_dados(datetime(2026, 1, 5), dias=7, intervalo=15, seed=42)
        temperature = data.loc[data["sensor_id"] == "sensor_temp", "valor"]
        luminosity = data.loc[data["sensor_id"] == "sensor_lux", "valor"]
        occupancy = data.loc[data["sensor_id"] == "sensor_ocupacao", "valor"]
        self.assertTrue(temperature.between(16, 32).all())
        self.assertTrue(luminosity.between(0, 1000).all())
        self.assertTrue(set(occupancy.unique()).issubset({0, 1}))

    def test_timestamps_follow_requested_interval(self):
        data = gerar_dados(datetime(2026, 1, 1), dias=1, intervalo=30, seed=42)
        timestamps = pd.DatetimeIndex(
            data["timestamp"].drop_duplicates().sort_values()
        )
        self.assertEqual(len(timestamps), 48)
        self.assertTrue(
            (
                timestamps.to_series().diff().dropna()
                == pd.Timedelta(minutes=30)
            ).all()
        )

    def test_saves_csv_and_creates_parent_directory(self):
        data = gerar_dados(datetime(2026, 1, 1), dias=1, intervalo=60, seed=42)
        with tempfile.TemporaryDirectory() as temporary_directory:
            output = Path(temporary_directory) / "generated" / "measurements.csv"
            salvar_dados(data, output)
            self.assertTrue(output.is_file())
            saved_data = pd.read_csv(output)
            self.assertEqual(len(saved_data), len(data))
            self.assertEqual(
                list(saved_data.columns), ["timestamp", "sensor_id", "valor"]
            )

    def test_rejects_non_positive_configuration(self):
        with self.assertRaises(ValueError):
            validar_configuracoes(0, 15)
        with self.assertRaises(ValueError):
            validar_configuracoes(1, 0)

    def test_rejects_interval_that_does_not_divide_a_day(self):
        with self.assertRaises(ValueError):
            validar_configuracoes(1, 7)

    def test_rejects_non_integer_configuration(self):
        with self.assertRaises(ValueError):
            validar_configuracoes(1.5, 15)
        with self.assertRaises(ValueError):
            validar_configuracoes(1, 15.5)

    def test_rejects_invalid_start_date(self):
        with self.assertRaises(ValueError):
            gerar_dados("2026-01-01", dias=1, intervalo=60, seed=42)

    def test_rejects_dataframe_with_unexpected_columns(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            output = Path(temporary_directory) / "measurements.csv"
            with self.assertRaises(ValueError):
                salvar_dados(pd.DataFrame({"timestamp": []}), output)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
