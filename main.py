from login import SistemaAutenticacion


def mostrar_menu_principal():
    #Muestra el menú principal
    print("\n" + "="*50)
    print("SISTEMA DE AUTORIZACIÓN DE USUARIOS")
    print("="*50)
    print("1. Registrar nuevo usuario")
    print("2. Iniciar sesión")
    print("3. Salir")
    print("="*50)


def mostrar_datos_usuarios(sistema):
    #Muestra todos los usuarios registrados (solo para pruebas)
    print("\nUsuarios registrados en el sistema:")
    if not sistema.obtener_todos_usuarios():
        print("   No hay usuarios registrados")
    else:
        for usuario in sistema.obtener_todos_usuarios():
            print(f"   - {usuario.correo}")


def main():
    sistema = SistemaAutenticacion(intentos_max=4)
    
    while True:
        mostrar_menu_principal()
        
        opcion = input("\nSelecciona una opción (1-3): ").strip()
        
        if opcion == "1":
            # Registro
            print("\n" + "-"*50)
            print("REGISTRO DE NUEVO USUARIO")
            print("-"*50)
            correo = input("Ingresa tu email: ").strip()
            password = input("Ingresa tu contraseña: ").strip()
            
            exito, mensaje = sistema.registrar_usuario(correo, password)
            print(mensaje)
            
            mostrar_datos_usuarios(sistema)
        
        elif opcion == "2":
            # Login
            print("\n" + "-"*50)
            print("INICIAR SESIÓN")
            print("-"*50)
            
            exito_login = sistema.login()
            
            if exito_login:
                print("\n Bienvenidx al sistema del restaurante")
                break
        
        elif opcion == "3":
            print("\n  Gracias por usar el sistema.")
            break
        
        else:
            print("Opción invalida. Intenta de nuevo.")


if __name__ == "__main__":
    main()
