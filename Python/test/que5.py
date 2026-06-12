class AccountLockedError(Exception):
    pass


class Login:
    def __init__(self):
        self.__password = "python@123"
        self.__attempts = 3

    def login(self, password):
        if password == self.__password:
            print("Login successful!")
        else:
            self.__attempts -= 1
            print("Wrong password!")
            print("Remaining attempts:", self.__attempts)

            if self.__attempts == 0:
                raise AccountLockedError("Account Locked")


obj = Login()

try:
    while True:
        pwd = input("Enter Password: ")
        obj.login(pwd)

except AccountLockedError as e:
    print(e)

finally:
    print("Login Process Finished")