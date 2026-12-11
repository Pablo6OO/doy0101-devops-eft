import unittest
from app.main import sumar, validar_entrada


class TestMicroservicioBase(unittest.TestCase):
    def test_sumar(self):
        self.assertEqual(sumar(2, 3), 5)

    def test_validar_entrada_valida(self):
        self.assertTrue(validar_entrada("ok"))

    def test_validar_entrada_vacia(self):
        self.assertFalse(validar_entrada("   "))


if __name__ == "__main__":
    unittest.main()
