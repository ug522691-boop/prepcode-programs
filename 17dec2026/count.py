class dog:
    count=0

    def __init__(self,name):
        self.name=name
        dog.count+=1

        a=dog("rex")
        b=dog("fido")
        print(a.name,b.name,dog.count)