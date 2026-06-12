class instagram :
    __password = "akshaay1234"
    __follower = 500

    def change_password(self,old,new):
        if old== self.__password:
            self.__password = new
            print("password changed succesffully!")
        else:
            print("wrong password!")  

    def add_follower(self):
        self.__follower+= 1
        print ("new follower:{self._follower}")  


    def get_followers(self):
        print(f"follower:{self.__follower}")      



acc=instagram()
acc.change_password("rahul12234","khushi1234")
acc.add_follower()
acc.get_followers()

print(acc.__password)
print(acc.__follower)

