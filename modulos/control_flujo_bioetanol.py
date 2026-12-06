"""Módulo de simulación y control de caudal para producción de bioetanol."""


def simular_control_caudal(caudal_inicial: float = 10.0, ciclos: int = 50) -> float:
    """Ejecuta el lazo de control y ajuste de caudal durante un número de ciclos."""
    caudal = float(caudal_inicial)

    for ciclo in range(ciclos):
        print(f"Ciclo {ciclo + 1:02d} | Caudal actual: {caudal:.2f}")

        if caudal > 25:
            print("VALIDACIÓN: Lote descartado por turbulencia")
            break

        if caudal < 12:
            print("Ajuste: Abriendo electroválvula de entrada")
            caudal += 1.5
        elif 12 <= caudal <= 18:
            print("Ajuste: Caudal de destilación en zona óptima")
            caudal += 0.1
        else:
            print("Ajuste: Cerrando compuerta por exceso de flujo")
            caudal -= 2.0

    return caudal


if __name__ == "__main__":
    simular_control_caudal(caudal_inicial=10.0)
