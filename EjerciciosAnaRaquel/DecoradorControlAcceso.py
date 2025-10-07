def verificar_acceso_entorno(funcion):
    def wrapper(*arg, **kwargs):
        entorno = obtener_entorno()
        if entorno == "produccion":
            print("Acceso permitido en el entorno de produccion")
            return (funcion(*arg,*kwargs))
        else:
            print("Acceso restringido en el entorno de desarrollo")
    return wrapper            

@verificar_acceso_entorno
def subir_documento(documento):
    print(f"Subiendo documento {documento}")

@verificar_acceso_entorno
def eliminar_documento(documento):
    print(f"Eliminando documento {documento}")  

#////////////////Etorno de produccion
def obtener_entorno():
    return "produccion"    
subir_documento("Documento A")
eliminar_documento("Documento B")

#////////////////Etorno de desarrollo
def obtener_entorno():
    return "desarrollo"    
subir_documento("Documento A")
eliminar_documento("Documento B")