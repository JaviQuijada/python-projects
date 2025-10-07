# Repite los carácteres

''' Crea un script que acepte un string de 5 caracteres y devuelva otro string con todos los caracteres 
duplicados. Si el input es ‘sbc56’, el output deberá ser ‘ssbbcc5566’'''
print("Introduce un string de 5 caracteres")
string = input()
string_repetido = ""
for i in string:
    string_repetido += i * 2
print(string_repetido)