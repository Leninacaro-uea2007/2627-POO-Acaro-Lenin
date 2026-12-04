# Definición de la clase Automovil (Objeto del mundo real)
class Automovil:
    # Método constructor con los atributos de la clase
    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.velocidad = 0
        self.encendido = False

    # Método 1: Mostrar los datos del automóvil
    def mostrar_informacion(self):
        estado = "Encendido" if self.encendido else "Apagado"
        print(f"Vehículo: {self.marca} {self.modelo} | Color: {self.color} | Estado: {estado} | Velocidad: {self.velocidad} km/h")

    # Método 2: Encender el vehículo
    def encender(self):
        if not self.encendido:
            self.encendido = True
            print(f"El {self.marca} {self.modelo} se ha encendido.")
        else:
            print(f"El {self.marca} {self.modelo} ya estaba encendido.")

    # Método 3: Acelerar el vehículo
    def acelerar(self, incremento):
        if self.encendido:
            self.velocidad += incremento
            print(f"El {self.marca} aceleró. Velocidad actual: {self.velocidad} km/h.")
        else:
            print(f"No se puede acelerar. Primero enciende el {self.marca} {self.modelo}.")


# --- Creación de objetos (Instancias de la clase) ---
mi_auto1 = Automovil("Toyota", "Corolla", "Blanco")
mi_auto2 = Automovil("Chevrolet", "Tracker", "Negro")

# Uso de los métodos con el primer objeto
print("--- PRUEBA AUTOMÓVIL 1 ---")
mi_auto1.mostrar_informacion()
mi_auto1.acelerar(20)  # Intentará acelerar apagado
mi_auto1.encender()
mi_auto1.acelerar(40)
mi_auto1.mostrar_informacion()

print("\n--- PRUEBA AUTOMÓVIL 2 ---")
# Uso de los métodos con el segundo objeto
mi_auto2.encender()
mi_auto2.acelerar(60)
mi_auto2.mostrar_informacion()