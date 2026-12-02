print("----------bienvenida a mi calculadora")
print(" ")
while True:
    print("")
    print("¿Qué operación deseas realizar?")
    print("1.sumar")
    print("2.restar")
    print("3.division")
    print("4.mutiplicacion")
    print("5.salir")
    print("____________________-------________")

    opción = input("elige una opción: ")
    if opción == "1":
        num1 = input("ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero: ")
        num2 = int(num2)
        print("el resultado de la suma: ",num1 + num2)

    elif opción == "2":
         num1 = input("ingresa el primer numero: ")
         num1 = int(num1)

         num2 = input("ingresa el segundo numero: ")
         num2 = int(num2)
         print("el resultado de la resta : ",num1-num2)
    elif opción == "3":
         num1 = input("ingresa el primer numero: ")    
         num1 = int(num1)

         num2 = input("ingrese el segundo numero: ")
         num2 = int(num2)
         print("el resultado de la división :",num1/num2)
    elif opción == "4":
         num1 = input("ingrese el primer numero: ") 
         num1 = int(num1)   

         num2 = input("ingrese el segundo número: ")
         num2 = int(num2)
         print("el resultado de la multiplicación : ",num1*num2)
    elif opción == "5":
         print("¡gracias por usar la calculadora¡") 
         break
    else:
         print("opción incorrecta.Intenta nuevamente.") 
         print("--------------------------------------------------")
         print("gracias por su compra" ) 
         print("--------------------------------------------------")




         


