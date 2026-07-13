class Producto:
    
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
    
    def actualizar_precio(self, nuevo_precio):
        self.precio = nuevo_precio
        
    def actualizar_cantidad(self, nueva_cantidad):
        self.cantidad = nueva_cantidad
    
    def calcular_valor_total(self):
        return self.precio * self.cantidad
    
    def __str__(self):
        return f"{self.nombre} (${self.precio}) - Cantidad: {self.cantidad}"
        
class Inventario:
    
    def __init__(self):
        self.lista_productos = []
    
    def agregar_producto(self, nombre, precio, cantidad):
        nuevo_producto = Producto(nombre, precio, cantidad)
        self.lista_productos.append(nuevo_producto)
        print(f"¡Producto '{nombre}' agregado con éxito!")
            
    def buscar_producto(self, nombre):
        for prod in self.lista_productos:
            if prod.nombre == "nombre":
                return prod.nombre
            else:
                return None
            
    def calcular_valor_inventario(self):
        suma = 0.0
        for prod in self.lista_productos:
            suma = suma + prod.precio * prod.cantidad 
        
    def listar_productos(self):
        for prod in self.lista_productos:
            print(prod)