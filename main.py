
producto = "Lata de atun "

lista_producto = ["Choclo", "Atun", "Zanahoria", "Coca cola"]
print(lista_producto)

tupla_productos = ("Durazno", "Mantca", "Harina") #No permitre sumarle nada 

lista_producto.append("Naranja ") #Agraga un elemnto a la lista de corchetes 

print(lista_producto)

lista_producto.pop() #Elimina el ultimo elemento de la lista
print(lista_producto)

print(len(lista_producto)) #para saber la cantidad de cualquier lista de caracteres o de elementos 


#Diccionario es estructura (almacena datos de clave valor )
persona = {
    "nombre": "Tamara ",
    "Apellido": "Mendoza",
    "Edad": 23,
    "Licencia de conducir": False
}
persona["email"] ="Tamaraa3094@gmail.com"  #De esta forma podemos sumar elemntos a un usuario ya existente y se agregaran automaticamente 
print(persona)
print(persona["nombre"])


#Funcion
def suma(a,b):
    resultado = a+b
    return a+b

def resta(a,b):
    resultado = a-b
    return a-b 

def multiplicacion(a,b):
    return a*b

def division(a,b):
    return a/b

def menu():
    print("Bienvenido a la calcula de Tami")
    print("1. Suma")
    print("2. Resta")
    print("3. Multipicacion")
    print("4. Division")
    print("5. Salir del programa:")

def main():
    while True:
      menu()

      try:
            opcion =int(input("Ingrese una opcion: "))

            num1 = int(input("Ingrese el primer numero"))
            num2 = int(input("Ingrse el segundo numero"))

            match opcion:
             case 1:
                resultado = suma(num1,num2)
             case 2: 
                resultado = resta(num1,num2)  
             case 3:
                    resultado = multiplicacion(num1,num2)
             case 4:
                    resultado = division(num1,num2)    
             case 5:
                    print("Saliendo del programa...")
             case _:
                    print("La operacion ingresada no existe")                 

      except ValueError:
         print("El valor ingresado no es valido:")
      except ZeroDivisionError:
          print("No se puede dividir por 0 ") 
      else:
          print(f"El resiltado es :{resultado}")  

main() 
                  


