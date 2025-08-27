class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    
    # Método para mostrar los datos
    def mostrar_datos(self):
        print(f"Nombre: {self.nombre}, Edad: {self.edad}")
    
    # Método para determinar si es mayor de edad
    def es_mayor_de_edad(self):
        if self.edad >= 18:
            return f"{self.nombre} es mayor de edad "
        else:
            return f"{self.nombre} NO es mayor de edad "


# Crear instancias de Persona
persona1 = Persona("Ana", 20)   # Mayor de edad
persona2 = Persona("Luis", 15)  # Menor de edad

# Mostrar datos y resultados
persona1.mostrar_datos()
print(persona1.es_mayor_de_edad())

persona2.mostrar_datos()
print(persona2.es_mayor_de_edad())
