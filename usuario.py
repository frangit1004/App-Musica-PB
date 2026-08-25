

class Usuario:
    def __init__(self, nombre, correo, premium):
        self.nombre = nombre
        self.correo =  correo
        self.premium = premium
        self.playlists = []

    def crear_playlist(self,playlist):
        
        self.playlists.append(playlist)
        
        print(f"La Playlist '{playlist.nombre}' fue creada por {self.nombre}.")

    def mostrar_informacion(self):
        print(f"\n---USUARIO---") 
        print(f"Nombre: {self.nombre}") 
        print(f"Correo: {self.correo}")

        if self.premium:
            print("Tipo de cuenta: PREMIUM") 
        else:
            print("Tipo de cuenta: GRATUITA")
        