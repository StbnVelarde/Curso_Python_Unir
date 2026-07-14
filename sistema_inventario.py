class Producto:
    
    def __init__(self, nombre, precio, cantidad):
        if not isinstance(nombre, str):
            raise TypeError("El nombre deber ser una cadena de texto")
        if not isinstance(precio, (int, float)):
            raise TypeError("El precio debe ser un número")
        if not isinstance(cantidad, int):
            raise TypeError("La cantidad debe ser un número entero")
        
        if not nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacio")
        if precio < 0:
            raise ValueError("El precio no puede ser menor que cero")
        if cantidad < 0:
            raise ValueError("La camtidad no puede ser menor que cero")
        
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
    
    def actualizar_precio(self, nuevo_precio):
        if not isinstance(nuevo_precio, (int, float)):
            raise TypeError("El precio debe ser un número")
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser menor que cero")
        self.precio = nuevo_precio
        
    def actualizar_cantidad(self, nueva_cantidad):
        if not isinstance(nueva_cantidad, int):
            raise TypeError("El cantidad debe ser un número entero")
        if nueva_cantidad < 0:
            raise ValueError("La camtidad no puede ser menor que cero")
        self.cantidad = nueva_cantidad
    
    def calcular_valor_total(self):
        return self.precio * self.cantidad
    
    def __str__(self):
        return f"{self.nombre} (${self.precio}) - Cantidad: {self.cantidad}"
        
class Inventario:
    
    def __init__(self):
        self.lista_productos = []
    
    def agregar_producto(self, producto):
        if not isinstance(producto, Producto):
            raise TypeError("Solo se pueden agregar ojetos de la clase Producto")
        self.lista_productos.append(producto)
        print(f"¡Producto '{producto.nombre}' agregado con éxito!")
            
    def buscar_producto(self, nombre):
        for prod in self.lista_productos:
            if prod.nombre.lower() == nombre.lower():
                return prod
        return None
            
    def calcular_valor_inventario(self):
        suma = 0.0
        for prod in self.lista_productos:
            suma = suma + prod.precio * prod.cantidad 
        return suma
        
    def listar_productos(self):
        if not self.lista_productos:
            print("El inventario está vacío")
            return
        for prod in self.lista_productos:
            print(prod)
            
def menu_principal(inventario):
    
    while True:
        print("------------------------------")
        print("             Menú             ")
        print("------------------------------")
        print("1. Agregar producto")
        print("2. Buscar producto")
        print("3. Listar productos")
        print("4. Calcular valor total del inventario")
        print("5. Salir")
        
        respuesta = input("Ingrese el numeró de la opción")
        
        if respuesta == "1":
            try:
                nombre = input("Ingrese el nombre del producto")
                precio = float(input("Ingrese el precio del producto"))
                cantidad = int(input("Ingrese el cantidad del producto"))
                nuevo_prod = Producto(nombre, precio, cantidad)
                inventario.agregar_producto(nuevo_prod)
                print("Producto agregado")
            except ValueError:
                print("Error en los datos. Intente de nuevo.")
            except TypeError:
                print("Error de tipo. Intente de nuevo.")
                
        elif respuesta == "2":
            nombre = input("Ingrese el nombre del producto buscado")
            producto_encontrado = inventario.buscar_producto(nombre)
            
            if producto_encontrado:
                print("Producto encontrado:")
                print(producto_encontrado)
            else:
                print("Producto no encontrado.")
                
        elif respuesta == "3":
            print("\n--- Lista de Productos ---")
            print(inventario.listar_productos())
            
        elif respuesta == "4":
            suma = inventario.calcular_valor_inventario()
            print("El total del inventario es " + str(suma))
            
        elif respuesta == "5":
            print("Saliendo del sistema... ¡Hasta luego!")
            break
        
        else:
            print("El valor ingresado es incorrecto, vuelva a intentar")
            
if __name__ == "__main__":
    inventario = Inventario()
    menu_principal(inventario)            