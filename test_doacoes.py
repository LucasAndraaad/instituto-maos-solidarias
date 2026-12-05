import unittest


def calcular_total_doacao(quantidade, valor_unitario):
    if quantidade < 0 or valor_unitario < 0:
        raise ValueError("Valores não podem ser negativos")
    return quantidade * valor_unitario


class TestDoacoes(unittest.TestCase):
    def test_unitario_calculo_total(self):
        self.assertEqual(calcular_total_doacao(4, 15), 60)

    def test_integracao_fluxo_cadastro_e_consulta(self):
        registos = []
        item = {"item": "Cesta básica", "quantidade": calcular_total_doacao(2, 1)}
        registos.append(item)

        self.assertEqual(len(registos), 1)
        self.assertEqual(registos[0]["item"], "Cesta básica")
        self.assertEqual(registos[0]["quantidade"], 2)


if __name__ == "__main__":
    unittest.main()