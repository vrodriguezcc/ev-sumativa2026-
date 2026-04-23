#Definir clase
class Empleado:
    def __init__(self, nombre:str, telefono:int, direccion:str):
        self.nombre = nombre # SHIFT + ALT + Flecha hacia abajo
        self.telefono = telefono 
        self.direccion = direccion 
        
    def __str__(self):
        return f'Datos empleados {self.nombre} - {self.telefono} - {self.direccion}'
    
#crear 6 objetos
empleado1 = Empleado('Jair Vargas', 912345678, 'Av falsa 1234')
empleado2 = Empleado('Johann Peña',987654321,'Morro Arica')
empleado3 = Empleado('Nathaly Mamani',956781234,'Av Mi Casa')
empleado4 = Empleado('Matias Ventura',956781234,'Av Mi Casa')
empleado5 = Empleado('Miguel Diaz',956781234,'Av Mi Casa')
empleado6 = Empleado('Matias Ventura',956781234,'Av Mi Casa')

print(empleado1)
print(empleado2)
print(empleado3)
print(f'La lista de empleados es {empleado1} - {empleado2} - {empleado3}')

# verificar si dos empleados son iguales
if empleado4 == empleado6:
    print(f'Tanto {empleado4} como {empleado6} son iguales')
else:
    print('Son Diferentes')
    
# solicitar al usuario que agregue un empleado
nombre = input('Ingrese el nombre del empleado : ')
telefono = int(input('Ingrese el telefono del empleado : '))
direccion = input('Ingrese la direccion del empleado : ')

# crear objeto
empleado7 = Empleado(nombre=nombre, telefono=telefono, direccion=direccion)
print(f'El ultimo empleado agregado es {empleado7}')

