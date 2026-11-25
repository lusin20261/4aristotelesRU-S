print("----------bienvenida a mi calculadora")
print(" ")
while True:
    print("")
    print("¿Qué operación deseas realizar?")
    print("1.sumar")
    print("2.restar")
    print("3.salir")
    print("____________________-------________")

    opción = input("elige una opción: ")
    if opción == "1":
        num1 = input("ingresa el primer número: ")
        num1 = int("num1")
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
         print("¡gracias por usar la calculadora¡") 
         break
    else:
         print("opción incorrecta.Intenta nuevamente.") 
print 



         


