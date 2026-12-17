class account:
    def __init__(self,owner):
        self.owner=owner
        self.__balance=0

        #porperty
        def balance(self):
            return self.__balance

            def deposite(self,amount):