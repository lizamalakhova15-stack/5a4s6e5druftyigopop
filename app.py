class BankAccount:
    def __init__(self, initial_balance=0.0):
        self.__balance = initial_balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return True
        return False


class UserProfile:
    def __init__(self, email):
        self.__email = email

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, new_email):
        if "@" in new_email:
            self.__email = new_email
        else:
            raise ValueError("Email повинен містити символ '@'")


class Battery:
    def __init__(self, charge=100):
        self.__charge = None
        self.charge = charge

    @property
    def charge(self):
        return self.__charge

    @charge.setter
    def charge(self, value):
        self.__charge = max(0, min(100, value))


class Speaker:
    def __init__(self, volume=0):
        self.__volume = None
        self.volume = volume

    @property
    def volume(self):
        return self.__volume

    @speaker_volume.setter if 'speaker_volume' in locals() else volume.setter
    def volume(self, value):
        self.__volume = max(0, min(10, value))


class Character:
    def __init__(self, health=100):
        self.__health = health

    @property
    def health(self):
        return self.__health

    def take_damage(self, amount):
        self.__health = max(0, self.__health - amount)

    def heal(self, amount):
        self.__health = min(100, self.__health + amount)


class PasswordManager:
    def __init__(self, initial_password):
        if len(initial_password) < 8:
            raise ValueError("Пароль повинен містити щонайменше 8 символів")
        self.__password = initial_password

    def change_password(self, old_password, new_password):
        if old_password != self.__password:
            raise ValueError("Старий пароль введено неправильно")
        
        if len(new_password) < 8:
            raise ValueError("Новий пароль повинен містити щонайменше 8 символів")
        
        self.__password = new_password
        return True
