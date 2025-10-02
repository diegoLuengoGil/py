class Alumno:
    def __init_(self, dni, nombre, edad):
        self.dni = dni
        self.nombre = nombre
        self.edad = edad


class Cursos:
    def __init__(self, nombre):
        self.nombre = nombre
        self.alumnos = []

    def agregarAlumno(self, alumno):
        self.alumnos.append(alumno)

    def aCadena(self):

        print(f"\n--- Alumnos del curso '{self.nombre}'.")

        if not self.alumnos:
            print("No hay alumnos en el curso")
        else:
            for alumno in self.alumnos:
                print(alumno.nombre)


def principal(cursos):
    nombreCurso = input("Introduce el nombre de un curso")
    objCurso = Cursos(nombreCurso)

    if objCurso not in cursos:
        cursos.append(objCurso)

    introduciendo = True

    while introduciendo:
        opcion = input("¿Quieres agregar un alumno (S/N)?")

        if opcion == "S":
            nombreAlumno = input("Introduce el nombre del Alumno")
            edadAlumno = input("Introduce la edad del Alumno")
            dniAlumno = input("Introduce el DNI del Alumno")

            objAlumno = Alumno(dniAlumno, nombreAlumno, edadAlumno)

            if objAlumno not in objCurso.alumnos:
                objCurso.agregarAlumno(objAlumno)

        elif opcion == "N":
            introduciendo = False


def menuPrincipal():
    cursos = []
    opcion = -1

    while opcion != 6:
        print("Elige una opcion: ")
        print("1. Agregar un curso")
        print("2. Agregar un alumno")
        print("3. Mostrar todos los cursos")
        print("4. Mostrar todos los alumnos")
        print("5. Mostrar los alumnos de un curso")
        print("6. Salir")

        opcion = input()

        if opcion == 1:
            principal(cursos)


def main():
    print("Gestión de Alumnos iniciada.")
    menuPrincipal()


if __name__ == "__main__":
    main()
