from contenido import Contenido
from cancion import Cancion
from podcast import Podcast
from artista import Artista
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


if __name__ == "__main__":
    main()