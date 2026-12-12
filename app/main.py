import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse


def sumar(a: int, b: int) -> int:
    return a + b


def validar_entrada(valor: str) -> bool:
    return bool(valor and valor.strip())


class MicroservicioHandler(BaseHTTPRequestHandler):
    def _enviar_json(self, status_code: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)

        if parsed.path == "/health":
            self._enviar_json(200, {"status": "ok", "service": "doy0101-app"})
            return

        if parsed.path == "/sumar":
            try:
                a = int(query.get("a", [""])[0])
                b = int(query.get("b", [""])[0])
            except ValueError:
                self._enviar_json(400, {"error": "Parámetros 'a' y 'b' deben ser enteros"})
                return
            self._enviar_json(200, {"a": a, "b": b, "resultado": sumar(a, b)})
            return

        if parsed.path == "/validar":
            valor = query.get("valor", [""])[0]
            self._enviar_json(200, {"valor": valor, "valido": validar_entrada(valor)})
            return

        self._enviar_json(404, {"error": "Ruta no encontrada"})

    def log_message(self, format: str, *args) -> None:
        # Evita ruido excesivo en consola manteniendo salida limpia
        return


def crear_servidor(host: str = "0.0.0.0", port: int = 8080) -> ThreadingHTTPServer:
    return ThreadingHTTPServer((host, port), MicroservicioHandler)


if __name__ == "__main__":
    servidor = crear_servidor("0.0.0.0", 8080)
    print("Microservicio base activo en http://0.0.0.0:8080")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        servidor.server_close()
