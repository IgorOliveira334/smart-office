import unittest
from datetime import datetime

from src.simulador_smart_office import gerar_dados, validar_configuracoes


class SimuladorSmartOfficeTests(unittest.TestCase):
    def test_generates_three_sensor_rows_per_timestamp(self):
        data = gerar_dados(
            data_inicial=datetime(2026, 1, 1),
            dias=1,
            intervalo=60,
            seed=42,
        )

        self.assertEqual(len(data), 24 * 3)
        self.assertEqual(data["timestamp"].nunique(), 24)
        self.assertEqual(
            data.groupby("sensor_id").size().to_dict(),
            {
                "sensor_temp": 24,
                "sensor_lux": 24,
                "sensor_ocupacao": 24,
            },
        )

    def test_seed_makes_simulation_reproducible(self):
        kwargs = {
            "data_inicial": datetime(2026, 1, 1),
            "dias": 1,
            "intervalo": 30,
            "seed": 123,
        }

        first = gerar_dados(**kwargs)
        second = gerar_dados(**kwargs)

        self.assertTrue(first.equals(second))

    def test_occupancy_values_are_binary(self):
        data = gerar_dados(
            data_inicial=datetime(2026, 1, 5),
            dias=2,
            intervalo=15,
            seed=7,
        )
        occupancy = data.loc[
            data["sensor_id"] == "sensor_ocupacao", "valor"
        ]

        self.assertTrue(set(occupancy.unique()).issubset({0, 1}))

    def test_rejects_non_positive_configuration(self):
        with self.assertRaises(ValueError):
            validar_configuracoes(0, 15)

        with self.assertRaises(ValueError):
            validar_configuracoes(1, 0)

    def test_rejects_interval_that_does_not_divide_a_day(self):
        with self.assertRaises(ValueError):
            validar_configuracoes(1, 7)


if __name__ == "__main__":
    unittest.main()
