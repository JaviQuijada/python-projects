
usuarios_registrados = {
    "usuario1": {"contraseña": "contraseña123", "nombre_completo": "Juan Pérez", "correo_electronico": "juan@example.com"},
    "usuario2": {"contraseña": "password456", "nombre_completo": "Mária Gómez", "correo_electronico": "maria@example.com"},
    "usuario3": {"contraseña": "qwerty789", "nombre_completo": "Carlos Rodriguez", "correo_electronico": "carlos@example.com"},
}


def verificar_inicio_sesion(funcion):
    def wrapper(nombre_usuario, contraseña):
        if nombre_usuario in usuarios_registrados and usuarios_registrados[nombre_usuario]["contraseña"] == contraseña:
            print(f"Inicio de sesion exitoso para el usuario {nombre_usuario}")
            usuario_info = usuarios_registrados[nombre_usuario]
            return(funcion(usuario_info))
        else:
            print("Inicio de sesion fallido , comprueba tu nombre de usuario y contraseña")
    return wrapper

@verificar_inicio_sesion
def informacion_usuario(usuario_info):
    print("Informacion personal de usuario:")
    print("Nombre completo: ",usuario_info["nombre_completo"])
    print("Correo electronico: ", usuario_info["correo_electronico"])   

informacion_usuario("usuario1","contraseña123")    
informacion_usuario("usuario2","contraseña873")    
informacion_usuario("usuario2","password456")    