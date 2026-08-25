

class Playlist:

    def __init__(self, nombre , descripcion):
        self.nombre = nombre
        self.descripcion = descripcion
        self.canciones = []

    def agregar_cancion(self, cancion):
        
        self.canciones.append(cancion)

        print(f"'{cancion.titulo}' fue agregada a la Playlist {self.nombre}.")

    def eliminar_cancion(self, cancion):

        if cancion in self.canciones:
            self.canciones.remove(cancion)
            print(f"'{cancion.titulo}' fue removida de la Playlist...")
        else:
            print(f"La canción no está en la Playlist.")

    def mostrar_playlist(self):
        print(f"\n ---PLAYLIST--- ")
        print(f"Descripción: {self.descripcion}")

        if len(self.canciones) == 0:
            print("La Playlist está vacía..")
        else:
            for cancion in self.canciones:
                print(f"'{cancion.titulo}' ({cancion.genero})")