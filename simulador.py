from vehiculo import Vehiculo


class Flota:
    """Gestiona una colección de vehículos eléctricos de la ciudad."""

    def __init__(self) -> None:
        self._vehiculos: list[Vehiculo] = []

    def agregar_vehiculo(self, vehiculo: Vehiculo) -> None:
        """Añade un vehículo si su matrícula no está ya registrada."""
        for v in self._vehiculos:
            if v.matricula == vehiculo.matricula:
                raise ValueError(
                    f"Ya existe un vehiculo con matricula {vehiculo.matricula}."
                )
        self._vehiculos.append(vehiculo)

    def simular_jornada(self, distancia_km: float) -> dict[str, int]:
        """Simula un trayecto en todos los vehículos y devuelve estadísticas."""
        total_ok = 0
        total_fallos = 0

        for vehiculo in self._vehiculos:
            if vehiculo.conducir(distancia_km):
                total_ok += 1
            else:
                total_fallos += 1

        return {
            "exitosos": total_ok,
            "fallidos": total_fallos,
        }

    def recargar_flota_critica(
        self, umbral_bateria: float = 20.0, kwh_carga: float = 15.0
    ) -> int:
        """Recarga los vehículos con batería <= umbral_bateria y devuelve el total."""
        recargados = 0

        for vehiculo in self._vehiculos:
            if vehiculo.nivel_bateria <= umbral_bateria:
                vehiculo.recargar(kwh_carga)
                recargados += 1
