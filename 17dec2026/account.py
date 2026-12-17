class account:
    def __init__(self,owner):
        self.owner=owner
        self.__balance=0

        #porperty
        def balance(self):
            return self.__balance

            def deposite(self,amount):
                if amount<=0:
                    raise valuerror("amount must be positive")
                    self.__balance+=amount

                    def withdraw(self,amount):
                        if amount>self.__balance:
                            return False
                            self.__balance-=amount
                            return True


                            acct=account("asha")
                            acct.deposite(100)
                            ok=acct.withdraw(30)
                            print(acct.balance,ok)