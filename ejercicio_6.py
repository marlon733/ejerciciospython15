estudiantes = [("Ana", 4.5), ("Juan", 2.8), ("Maria", 3.9)]

"""
filtramos la dupla de estudiantes buscando la nota mayor a 3.0 

"""
aprobados = list(filter(lambda est: est[1] >= 3.0, estudiantes))

print("Estudiantes que aprobaron:", aprobados)