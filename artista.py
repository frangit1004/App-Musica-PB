class Artista:

    def __init__(self, nombre, genero):
        self.nombre = nombre
        self.genero = genero
        self.cancion = []

    def agregar_cancion(self, cancion):
        self.cancion.append(cancion)

        print(f"La canción '{cancion.titulo}' fue asociada"
                f" al artista {self.nombre}")

    def mostrar_informacion(self):

        print(f"\n ---Artista----")
        print(f"Nombre: {self.nombre}")
        print(f"Genero {self.genero}")
        print("Canciones")

        if len(self.canciones) ==  0:
            print("no hay canciones registradas")
        else:
            for cancion in self.canciones:
                print(f"- {cancion.titulo}")