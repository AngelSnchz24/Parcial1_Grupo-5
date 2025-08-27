#colocamos un usuario y contraseña para el acceso
Usuario_registrado = "Jose"
Contraseña_registrada = "1342"


usuario = input("Ingrese su nombre de usuario: ")
contraseña = input("Ingrese su contraseña: ")


#validamos el acceso
if usuario == Usuario_registrado and contraseña == Contraseña_registrada:
    print("Acceso concedido")
#creamos la cuenta con saldo privado
    class CuentaBancaria:
        def __init__(self, titular, saldo_inicial=0):
            self.titular = titular
            self.__saldo = saldo_inicial


        def depositar(self:str, monto:float):  #hacemos el método depositar
            if monto > 0:
                self.__saldo += monto
                print(f"Depósito exitoso. Nuevo saldo: {self.__saldo}")
            else:
                print("El monto a depositar debe ser positivo.")


        def retirar(self:str, monto:float):  #hacemos el método retirar y ponemos error si se intenta retirar de más
            if monto > 0:
                if self.__saldo >= monto:
                    self.__saldo -= monto
                    print(f"Retiro exitoso. Nuevo saldo: {self.__saldo}")
                else:
                    print("Fondos insuficientes.")
            else:
                print("El monto a retirar debe ser positivo.")
    # Creamos la cuenta bancaria y creamos un saldo inicial
    cuenta_1 = CuentaBancaria(Usuario_registrado, 100)


    while True:     #creamos un menu de opciones para el usuario
        print("\nOpciones:")
        print("1. Depositar")
        print("2. Retirar")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")


        if opcion == "1":
            monto = float(input("Ingrese el monto a depositar: "))
            cuenta_1.depositar(monto)
        elif opcion == "2":
            monto = float(input("Ingrese el monto a retirar: "))
            cuenta_1.retirar(monto)
        elif opcion == "3":
            print("Saliendo...")
            break
        else:
            print("Opción inválida. Intente de nuevo.")


else:
    print("Usuario o contraseña incorrectos.")
