def ingresar_calificaciones():
    nombres = []
    calificaciones = []
    
    while True:
        # Permite salir de inmediato si la lista está vacía en la primera iteración
        if len(nombres) == 0:
            opcion_inicial = input("¿Desea ingresar una materia? Si(s) o No(n): ").lower()
            if opcion_inicial == "n":
                return nombres, calificaciones

        materia = ""
        while materia == "":
            materia = input("Ingrese el nombre de la materia: ").strip()
            if materia == "":
                print("El nombre de la materia no puede estar vacío.")
        
        while True:
            try:
                # Se eliminó la línea duplicada que causaba el error fuera del bloque try
                calificacion = float(input(f"Ingrese la calificación de la materia {materia}: "))
                if 0 <= calificacion <= 10:
                    break
                else:
                    print("Error: la calificación debe estar entre 0 y 10.")
            except ValueError:
                print("Error: debe ingresar un número válido.")
        
        # Las inserciones a las listas se hacen sincronizadas al validar ambos datos
        nombres.append(materia)
        calificaciones.append(calificacion)
        
        while True:
            continuar = input("¿Desea continuar ingresando materias? Si(s) o No(n): ").lower()
            if continuar == "n":
                return nombres, calificaciones 
            elif continuar == "s":
                break
            
def calcular_promedio(calificaciones):  
    # Corrección: Validación para evitar ZeroDivisionError si la lista está vacía
    if not calificaciones:
        return 0.0
    return sum(calificaciones) / len(calificaciones)         
    
def determinar_estado(calificaciones, umbral = 5.0):
    aprobadas = []
    reprobadas = []
    
    for i in range(len(calificaciones)):
        if calificaciones[i] < umbral:
            reprobadas.append(i)
        else:
            aprobadas.append(i)
    
    return aprobadas, reprobadas

def encontrar_extremos(calificaciones):
    # Corrección de estilo: Evitar sombrear las funciones nativas min() y max() de Python
    idx_min = 0
    idx_max = 0
    for i in range(len(calificaciones)):
        if calificaciones[i] < calificaciones[idx_min]:
            idx_min = i
        if calificaciones[i] > calificaciones[idx_max]:
            idx_max = i
            
    return idx_min, idx_max

def main():
    nom, cal = ingresar_calificaciones()

    # Caso especial: Lista vacía al inicio (Ahora sí es accesible)
    if len(nom) == 0:
        print("\nNo se ha ingresado materia alguna.")
        return

    # Corrección: Mostrar de forma explícita el listado completo de materias con sus notas
    print("\n========================================")
    print("      RESUMEN COMPLETO DE MATERIAS      ")
    print("========================================")
    for i in range(len(nom)):
        print(f"- {nom[i]}: {cal[i]:.2f}")
    print("========================================\n")

    # Cálculos y resultados principales
    print(f"El promedio de las calificaciones es: {calcular_promedio(cal):.2f}")
    apro, repro = determinar_estado(cal, 5.0)
    
    # Manejo robusto en caso de que no haya aprobadas o reprobadas para evitar strings vacíos
    if apro:
        mat_apro = "Las materias aprobadas son: " + ", ".join([nom[i] for i in apro])
        print(mat_apro)
    else:
        print("No hay materias aprobadas.")
        
    if repro:
        mat_repro = "Las materias reprobadas son: " + ", ".join([nom[i] for i in repro])
        print(mat_repro)
    else:
        print("No hay materias reprobadas.")
    
    idx_min, idx_max = encontrar_extremos(cal)
    print(f"La materia con mejor calificación es {nom[idx_max]} ({cal[idx_max]})")
    print(f"La materia con peor calificación es {nom[idx_min]} ({cal[idx_min]})")

if __name__ == "__main__":
    main()
