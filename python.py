class BankAccount:
    def __init__(self, balance):
        self.__balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print('Недостатьня сума для депозиту.')

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print('Недостатьно коштів на рахунку.')

    @property
    def balance(self):
        return self.__balance
    
class UserProfile:
    def __init__(self, email):
        self.__email = None
        self.email = email

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, value):
        if "@" in value:
            self.__email = value
        else:
            print("Помилка: Невірний формат email (відсутній @)")

class Battery:
    def __init__(self, charge=100):
        self.__charge = charge

    @property
    def charge(self):
        return self.__charge

    @charge.setter
    def charge(self, value):
        if 0 <= value <= 100:
            self.__charge = value
        else:
            print("Заряд має бути в межах від 0 до 100")

class Speaker:
    def __init__(self, volume=5):
        self.__volume = volume

    @property
    def volume(self):
        return self.__volume

    @volume.setter
    def volume(self, value):
        if 0 <= value <= 10:
            self.__volume = value
        else:
            print("Гучність має бути від 0 до 10")

class Character:
    def __init__(self, health=100):
        self.__health = health

    @property
    def health(self):
        return self.__health

    def damage(self, amount):
        self.__health = max(0, self.__health - amount)

    def heal(self, amount):
        self.__health = min(100, self.__health + amount)

class PasswordManager:
    def __init__(self, password):
        self.__password = password

    def change_password(self, old_password, new_password):
        if old_password != self.__password:
            print("Помилка: Старий пароль невірний")
            return
        
        if len(new_password) >= 8:
            self.__password = new_password
            print("Пароль успішно змінено")
        else:
            print("Помилка: Новий пароль має бути не менше 8 символів")