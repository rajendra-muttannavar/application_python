class abc:

    def __init__(self):
        
        
        
        print(" init called")

    def show(self):
        print("In show")

obj1=abc()
obj1.show()

obj2=abc.__new__(abc)
obj2.show()
obj2.__init__()
