import json
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import urlopen

from app.main import crear_servidor, sumar, validar_entrada


class TestMicroservicioBase(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.server = crear_servidor("127.0.0.1", 0)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def test_sumar(self):
        self.assertEqual(sumar(2, 3), 5)

    def test_validar_entrada_valida(self):
        self.assertTrue(validar_entrada("ok"))

    def test_validar_entrada_vacia(self):
        self.assertFalse(validar_entrada("   "))

    def test_endpoint_health(self):
        with urlopen(f"http://127.0.0.1:{self.port}/health", timeout=3) as resp:
            self.assertEqual(resp.status, 200)
            data = json.loads(resp.read().decode("utf-8"))
            self.assertEqual(data["status"], "ok")

    def test_endpoint_sumar_y_error_400(self):
        with urlopen(f"http://127.0.0.1:{self.port}/sumar?a=4&b=6", timeout=3) as resp:
            self.assertEqual(resp.status, 200)
            data = json.loads(resp.read().decode("utf-8"))
            self.assertEqual(data["resultado"], 10)

        with self.assertRaises(HTTPError) as ctx:
            urlopen(f"http://127.0.0.1:{self.port}/sumar?a=abc&b=2", timeout=3)
        self.assertEqual(ctx.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
