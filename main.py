
from atm import Atm

pin = input("Ingresa tu pin: ")
atm = Atm(pin)

user_input = input(
    """ ¿Qué proceso desea realizar?
    1. Ingresa 1 para cambiar el pin
    2. Ingresa 2 para depositar
    3. Ingresa 3 para retirar
    4. Ingresa 4 para consultar el saldo
    """
)
if user_input == "1":
    new_pin = int(input("Ingresa el nuevo pin: "))
    atm.change_pin()
elif user_input == "2":
    amount = int(input("Ingresa la cantidad a depositar: "))
    atm.deposit(amount)
elif user_input == "3":
    amount = int(input("Ingresa la cantidad: "))
    atm.withdraw(amount)
elif user_input == "4":
    atm.show_balance()
else:
    print("Gracias por usar el servicio")
