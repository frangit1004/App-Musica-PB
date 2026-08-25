from contenido import Contenido
from cancion import Cancion
from podcast import Podcast
from artista import Artista
from playlist import Playlist
from usuario import Usuario
from album import Album
import os
os.system ("cls")

def main():
    
    #Crear Canción
    cancion_uno = Cancion("Solo",4.30, "R&B")
    cancion_dos = Cancion("Nights", 5.0, "R&B")

    #Crear Podcast
    podcast_uno = Podcast("Las Alucines", 120, "Comedia", 133)

    #Crear Artista
    nuevo_artista = Artista("Frank Ocean", "R&B")


    #Asociar las canciones al artista
    nuevo_artista.agregar_cancion(cancion_uno)
    nuevo_artista.agregar_cancion(cancion_dos)

    nuevo_artista.mostrar_informacion()

    #CREAR PLAYLIST

    nueva_playlist = Playlist("TEMAZOS", "Los mejores corta venas")

    #nueva_playlist.mostrar_playlist()

    nueva_playlist.agregar_cancion(cancion_uno)
    nueva_playlist.agregar_cancion(cancion_dos)

    nuevo_usuario = Usuario("Fran", "fran@gmail.com", True)
    nuevo_usuario.crear_playlist(nueva_playlist)

    nuevo_usuario.mostrar_informacion()

    nuevo_album = Album("Blond", "2016")
    nuevo_album.agregar_cancion(cancion_uno)
    nuevo_album.agregar_cancion(cancion_dos)
if __name__ == "__main__":
    main()