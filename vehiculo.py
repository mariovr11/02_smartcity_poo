class Vehiculo:
    """Molde que representa un vehículo eléctrico en el simulador municipal."""

    def __init__(self, matricula: str, modelo: str, capacidad_kwh: float):
        # Guardamos los datos recibidos dentro del propio objeto usando self
        self.matricula: str = matricula
        self.modelo: str = modelo
        self.capacidad_kwh: float = capacidad_kwh
        self.nivel_bateria: float = 100.0 # Comienza con la carga completa (%)
        self.kilometros_totales: float = 0.0
    
    def conducir(self, distancia_km: float) -> bool:
        """Simula un trayecto urbano. Consume 0.15 kWh por cada km recorrido."""
        energia_necesaria = distancia_km * 0.15
        porcentaje_consumido = (energia_necesaria / self.capacidad_kwh) * 100.0

        # Comprobamos si la batería actual cubre el consumo
        if self.nivel_bateria >= porcentaje_consumido:
            self.nivel_bateria -= porcentaje_consumido
            self.kilometros_totales += distancia_km
            return True # Trayecto realizado
        else:
            return False # Batería insuficiente: no se mueve
    
    def recargar(self, energia_kwh: float) -> float:
        porcentaje_recarga = (energia_kwh / self.capacidad_kwh) * 100.0
        self.nivel_bateria += porcentaje_recarga
        if self.nivel_bateria > 100.0:
            self.nivel_bateria = 100.0
        return self.nivel_bateria

    def obtener_estado(self) -> str:
        """Devuelve una ficha legible con la telemetría del vehículo."""
        return f"[{self.matricula}] {self.modelo} | Batería: {self.nivel_bateria:.1f}% | Total: {self.kilometros_totales} km"

        # En __init__: inicializamos el atributo protegido con guion bajo

@property
def nivel_bateria(self) -> float:
    """Getter: Devuelve el porcentaje de batería actual."""
    return self._nivel_bateria

@nivel_bateria.setter
def nivel_bateria(self, nuevo_nivel: float) -> None:
    """Setter: Valida que el nivel se encuentre siempre en el rango [0.0, 100.0]."""
    if nuevo_nivel < 0.0 or nuevo_nivel > 100.0:
        raise ValueError(f"Nivel de batería inválido: {nuevo_nivel}%. Debe estar entre 0 y 100.")
    self._nivel_bateria = nuevo_nivel

@property
def kilometros_totales(self) -> float:
    return self._kilometros_totales

@kilometros_totales.setter
def kilometros_totales(self, nuevos_km: float) -> None:
    if nuevos_km < self._kilometros_totales:
        raise ValueError("Los kilómetros no pueden disminuir (fraude de odómetro).")
    self._kilometros_totales = nuevos_km