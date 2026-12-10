class Vehiculo:
    """Molde que representa un vehículo eléctrico en el simulador municipal."""

    def __init__(self, matricula: str, modelo: str, capacidad_kwh: float):
        self.matricula: str = matricula
        self.modelo: str = modelo
        self.capacidad_kwh: float = capacidad_kwh

        # Inicializamos los atributos protegidos
        self._nivel_bateria: float = 100.0
        self._kilometros_totales: float = 0.0

    def conducir(self, distancia_km: float) -> bool:
        """Simula un trayecto urbano."""
        energia_necesaria = distancia_km * 0.15
        porcentaje_consumido = (energia_necesaria / self.capacidad_kwh) * 100.0

        if self.nivel_bateria >= porcentaje_consumido:
            self.nivel_bateria -= porcentaje_consumido
            self.kilometros_totales += distancia_km
            return True
        else:
            return False

    def recargar(self, energia_kwh: float) -> float:
        porcentaje_recarga = (energia_kwh / self.capacidad_kwh) * 100.0
        self.nivel_bateria += porcentaje_recarga

        if self.nivel_bateria > 100.0:
            self.nivel_bateria = 100.0

        return self.nivel_bateria

    def obtener_estado(self) -> str:
        """Devuelve una ficha legible con la telemetría del vehículo."""
        return f"[{self.matricula}] {self.modelo} | Batería: {self.nivel_bateria:.1f}% | Total: {self.kilometros_totales} km"

    @property
    def nivel_bateria(self) -> float:
        """Getter: Devuelve el porcentaje de batería actual."""
        return self._nivel_bateria

    @nivel_bateria.setter
    def nivel_bateria(self, nuevo_nivel: float) -> None:
        """Valida que la batería esté entre 0 y 100."""
        if nuevo_nivel < 0.0 or nuevo_nivel > 100.0:
            raise ValueError(
                f"Nivel de batería inválido: {nuevo_nivel}%. Debe estar entre 0 y 100."
            )
        self._nivel_bateria = nuevo_nivel

    @property
    def kilometros_totales(self) -> float:
        return self._kilometros_totales

    @kilometros_totales.setter
    def kilometros_totales(self, nuevos_km: float) -> None:
        if nuevos_km < self._kilometros_totales:
            raise ValueError("Los kilómetros no pueden disminuir (fraude de odómetro).")
        self._kilometros_totales = nuevos_km
class CocheElectrico(Vehiculo):
    """Subclase que representa un automóvil eléctrico de pasajeros."""

    def __init__(self, matricula: str, modelo: str, capacidad_kwh: float, plazas: int = 5):
        # 1. Delegamos en la superclase para inicializar los atributos comunes
        super().__init__(matricula, modelo, capacidad_kwh)
        # 2. Inicializamos el atributo exclusivo de esta subclase
        self.plazas: int = plazas

    def obtener_estado(self) -> str:
        """Sobreescribe obtener_estado() añadiendo las plazas del vehículo."""
        estado_base = super().obtener_estado()
        return f"{estado_base} | Plazas: {self.plazas}"
class PatineteElectrico(Vehiculo):
    """Subclase que representa un patinete eléctrico."""

    def __init__(self, matricula: str, modelo: str, capacidad_kwh: float, velocidad_maxima_kmh: float = 25.0):
        # 1. Inicializamos los atributos de la clase padre
        super().__init__(matricula, modelo, capacidad_kwh)

        # 2. Comprobamos el límite legal de velocidad
        if velocidad_maxima_kmh > 25.0:
            raise ValueError(
                "La velocidad máxima legal en ciudad es 25 km/h."
            )

        # 3. Guardamos el atributo propio del patinete
        self.velocidad_maxima_kmh = velocidad_maxima_kmh

    def conducir(self, distancia_km: float) -> bool:
        """Sobreescribe conducir con un consumo de 0.02 kWh/km."""

        energia_necesaria = distancia_km * 0.02
        porcentaje_consumido = (
            energia_necesaria / self.capacidad_kwh
        ) * 100.0

        if self.nivel_bateria >= porcentaje_consumido:
            self.nivel_bateria -= porcentaje_consumido
            self.kilometros_totales += distancia_km
            return True
        else:
            return False

    def obtener_estado(self) -> str:
        """Añade la velocidad máxima al estado del vehículo."""

        estado_base = super().obtener_estado()
        return f"{estado_base} | Vel. Máx: {self.velocidad_maxima_kmh} km/h"