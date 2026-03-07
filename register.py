class Usuario:    
    def __init__(self, correo, password):
        #Inicializa un nuevo usuario.
        self.correo = correo
        self.password = password
    
    def __repr__(self):
        #Representación legible del usuario
        return f"Usuario(correo='{self.correo}')"
    
    def verificar_password(self, password):
        #Verifica si la contraseña ingresada es correcta.
        return self.password == password
