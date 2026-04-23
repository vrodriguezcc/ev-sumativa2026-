# Definir la clase automovil
# SHIFT + ALT + A
class Automovil: 
    # definir constructor permite inicializar los atributos
    def __init__(self, marca, modelo):
        self.marca = marca # SHIFT + ALT + Flecha hacia abajo
        self.modelo = modelo
        
    def __str__(self):
        return f'Automovil {self.marca} y modelo {self.modelo}'
        
# objeto
mi_auto = Automovil('Toyota', 'Corolla')

# imprimir el resultado
print(mi_auto)