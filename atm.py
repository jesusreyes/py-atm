class Atm:
    def __init__(self, pin):
        self.__pin = pin # Private attribute
        self._balance = 1000 # Protected attribute

    def deposit(self, amount):
        self._balance += amount
        print("Deposito exitoso. Saldo actual:", self._balance)

    def withdraw(self, amount):
        if amount < self._balance:
            self._balance -= amount
            print("Retiro exitoso. Saldo actual:", self._balance)
        else:
            print("Fondos insuficientes.")

    def show_balance(self):
        print("Tu saldo actual:", self._balance)

    def change_pin(self, new_pin):
        if self.__pin != new_pin:
            self.__set_pin(new_pin)
            print("PIN modificado exitosamente.")
        else:
            print("El nuevo PIN no puede ser igual al anterior.")

    def __set_pin(self, new_pin): #Private method
            self.__pin = new_pin

