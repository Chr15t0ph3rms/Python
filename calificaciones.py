# Sistema de calificaciones

print("=== SISTEMA DE CALIFICACIONES ===")

cantidad = int(input("¿Cuántos alumnos deseas registrar?: "))

alumnos = []

for i in range(cantidad):
    print("\nAlumno", i + 1)

    nombre = input("Nombre del alumno: ")

    cal1 = float(input("Calificación 1: "))
    cal2 = float(input("Calificación 2: "))
    cal3 = float(input("Calificación 3: "))

    promedio = (cal1 + cal2 + cal3) / 3

    if promedio >= 6:
        estado = "Aprobado"
    else:
        estado = "Reprobado"

    alumnos.append({
        "nombre": nombre,
        "promedio": promedio,
        "estado": estado
    })

print("\n=== RESULTADOS FINALES ===")

for alumno in alumnos:
    print("-------------------------")
    print("Nombre:", alumno["nombre"])
    print("Promedio:", round(alumno["promedio"], 2))
    print("Estado:", alumno["estado"])

print("\nPrograma terminado.")