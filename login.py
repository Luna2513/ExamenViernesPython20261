from register import Usuario


class SistemaAutenticacion:
    
    def __init__(self, intentos_max=4):
        """
        Inicializa el sistema de autenticación.
        Intentos_max (int): Máximo de intentos para login (por defecto 4)
        """
        self.usuarios = []
        self.intentos_max = intentos_max
    
    def registrar_usuario(self, correo, password):
        """
        Registra un nuevo usuario en el sistema
        Verificar si el usuario ya existe
        """
        if self._usuario_existe(correo):
            return False, "Error: El usuario ya está registrado"
        
        # Crear y guardar el nuevo usuario
        usuario = Usuario(correo, password)
        self.usuarios.append(usuario)
        return True, "Usuario registrado exitosamente"
    
    def login(self):
        """
        Intenta iniciar sesión con correo y contraseña.
        Permite máximo 4 intentos antes de bloquear.
        """
        intentos = 0
        
        while intentos < self.intentos_max:
            correo = input("Correo: ")
            password = input("Contraseña: ")
            
            usuario = self._buscar_usuario(correo)
            
            # Si el usuario existe y la contraseña es correcta
            if usuario and usuario.verificar_password(password):
                print("Login exitoso")
                return True
            
            # Si no, incrementar intentos
            intentos += 1
            
            if intentos < self.intentos_max:
                intentos_restantes = self.intentos_max - intentos
                print(f"Credenciales incorrectas. Intentos restantes: {intentos_restantes}")
            else:
                print("Cuenta bloqueada por 24 horas")
                return False
        
        return False
    
    def _usuario_existe(self, correo):
        #Verifica si un usuario con ese correo ya existe.
        return any(usuario.correo == correo for usuario in self.usuarios)
    
    def _buscar_usuario(self, correo):
        #Busca un usuario por correo.
        for usuario in self.usuarios:
            if usuario.correo == correo:
                return usuario
        return None
    
    def obtener_todos_usuarios(self):
        #Retorna la lista de todos los usuarios registrados.
        return self.usuarios
