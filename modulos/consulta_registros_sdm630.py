"""Módulo de consulta segura de registros para analizador Eastron SDM630."""

POWER_SDM = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,
    },
    "0x46": {
        "phase": "System",
        "data_format": 32,
        "alarm_threshold": 52,
    },
}


def consultar_registros(
    registros: dict | None = None,
    intentos_maximos: int = 3,
) -> dict | None:
    """Consulta de forma segura un registro del SDM630 con límite de intentos."""
    mapa_registros = registros if registros is not None else POWER_SDM
    print("--- SISTEMA DE CONSULTA SEGURA DE REGISTROS (SDM630) ---")
    intentos_actuales = 0

    while intentos_actuales < intentos_maximos:
        print(f"\n[Intento {intentos_actuales + 1} de {intentos_maximos}]")
        direccion = input(
            "Ingrese la dirección hexadecimal del registro "
            "(ej. 0x00, 0x06, 0x46): "
        ).strip().lower()

        resultado = mapa_registros.get(direccion)

        if resultado:
            print(f"\n[ÉXITO] Registro encontrado en la dirección {direccion}:")
            print(f"  - Fase / Identificador: {resultado.get('phase')}")
            print(f"  - Formato de Dato:     {resultado.get('data_format')}")
            print(f"  - Umbral de Alarma:    {resultado.get('alarm_threshold')}")
            return resultado

        print(
            f"\n[CONTROLADO] La dirección '{direccion}' no existe en el mapa "
            "de memoria del SDM630."
        )
        intentos_actuales += 1

        if intentos_actuales < intentos_maximos:
            print(
                "Por favor, intente nuevamente con una dirección válida "
                "(0x00, 0x06, 0x46)."
            )
        else:
            print(
                "\n[AVISO] Se ha alcanzado el límite de intentos permitidos "
                "por control de seguridad."
            )

    return None


if __name__ == "__main__":
    consultar_registros()
