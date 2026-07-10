class Producto:
    
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
    
    def actualizar_precio(nuevo_precio):
        self.precio = nuevo_precio
        
    def actualizar_cantidad(nueva_cantidad):
        self.cantidad = nueva_cantidad
    
    def calcular_valor_total():
        return self.precio * self.cantidad
    
    def __str__():
        print(self.nombre)
        print(self.precio)
        print(self.cantidad)