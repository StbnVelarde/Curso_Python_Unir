def ingresar_calificaciones():
    nombres = []
    calificaciones = []
    
    continuar = "s"
    
    while True:
        materia = ""
        calificacion = -1
        while materia == "":
            materia = input("Ingrese el nombre de la materia: ")
            if materia == "":
                print("El nombre de la materia no puede estar vacío.")
                continue
        nombres.append(materia)
        while True:
            try:
                calificacion = float(input("Ingrese la calificacion de la materia " + materia + ":"))
                if 0 <= calificacion <= 10:
                    break
                else:
                    print("Error: la calificación debe estar entre 0 y 10.")
            except ValueError:
                print("Error: debe ingresar un número válido.")
            calificacion = float(input("Ingrese la calificacion de la materia " + materia + ":"))
        calificaciones.append(calificacion)
        while True:
            continuar = input("Desea continuar: Si(s) o No(n)")
            if continuar == "n":
                return nombres, calificaciones 
            elif continuar =="s":
                break
            
def calcular_promedio(calificaciones):  
    return sum(calificaciones)/len(calificaciones)         
    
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
    min = 0
    max = 0
    for i in range(len(calificaciones)):
        if calificaciones[i] < calificaciones[min]:
            min = i
        if calificaciones[i] > calificaciones[max]:
            max = i
            
    return min, max

def main():
    nom, cal = ingresar_calificaciones()
    #print(nom)
    #print(cal)

    if len(nom) == 0:
        print("No se ha ingresado materia alguna.")
        return

    
    print("El promedio de las calificaciones es " + str(calcular_promedio(cal)))
    apro, repro = determinar_estado(cal, 5.0)
    
    mat_apro = "Las materias aprobadas son: "
    for i in apro:
        mat_apro = mat_apro + nom[i] + ", " 
    print(mat_apro[:-2])
    
    mat_repro = "Las materias reprobadas son: "
    for i in repro:
        mat_repro = mat_repro + nom[i] + ", " 
    print(mat_repro[:-2])
    
    min, max = encontrar_extremos(cal)
    print("La materia con mejor calificacion es " + nom[max])
    print("La materia con peor calificacion es " + nom[min])

if __name__ == "__main__":
    main()
