from contenido import Contenido

class Podcast(Contenido):
    def __init__(self, titulo, duracion, categoria ,num_episodio):
        super().__init__(titulo, duracion)

        self.categoria = categoria
        self.num_episodio = num_episodio

    def reproducir(self):
        print(f"Reproduciendo podcast {self. titulo} Ep: {self.num_episodio}")

    def mostrar_informacion(self):
        print(f"\n ---Podcast---")
        print(f" Título: {self.titulo}")
        print(f" Duración: {self.duracion}")
        print(f" Categoría: {self.categoria}")
        print(f" Episodio: {self.num_episodio}")