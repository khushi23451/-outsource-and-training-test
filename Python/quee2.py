from abc import ABC, abstractmethod 

class ATM(ABC):

    def withdraw(self):
        pass

    def check_balance(self):
        pass


class SBI(ATM):
    def withdraw(self):
        server = "SBI CORE BANKING SERVER"
        language = " java 8"
        database ="oracle DB"


        print("BALANCE:100000")


sbi=SBI()
sbi.withdraw()
sbi.check_balance()






    