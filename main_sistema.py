"""Sistema integrado de control de flujo y consulta de registros."""

from modulos.consulta_registros_sdm630 import consultar_registros
from modulos.control_flujo_bioetanol import simular_control_caudal


def ejecutar_sistema():
    """Ejecuta los modulos integrados del sistema en secuencia."""
    print("=== INICIO DEL SISTEMA INTEGRADO (TAREAS 2 Y 3) ===")
    simular_control_caudal(caudal_inicial=10.0)
    print("\n" + "=" * 54 + "\n")
    consultar_registros()


if __name__ == "__main__":
    ejecutar_sistema()
