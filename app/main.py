def sumar(a: int, b: int) -> int:
    return a + b


def validar_entrada(valor: str) -> bool:
    return bool(valor and valor.strip())


if __name__ == "__main__":
    print("Microservicio base activo. Suma de prueba:", sumar(2, 3))
