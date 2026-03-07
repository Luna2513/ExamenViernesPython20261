def mostrar_datos_usuarios(sistema):
    #Muestra todos los usuarios registrados
    print("\nUsuarios registrados en el sistema:")
    if not sistema.obtener_todos_usuarios():
        print("   No hay usuarios registrados")
    else:
        for usuario in sistema.obtener_todos_usuarios():
            print(f"   - {usuario.correo}")