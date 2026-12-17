class point:
    node=0

    def __init__(self,x,y):
        self.x=x
        self.y=y
        point.node+=1

        @classmethod
        def origin(cls):
            return cls()


            @staticmethod
            def distance(a,b):
                return abs(a.x-b.x)+abs(a.y-b.y)

                p=ponint(3,4)
                d=point.origin()
                print(point.distance(p.d),point.node)