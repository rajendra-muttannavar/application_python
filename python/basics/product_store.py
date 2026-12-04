class product:
      count =0

      def __init__(self, name, price):
         self.name=name
         self.price=price
         product.count+=1

      def info(self):
           print(f"product name {self.name} and price is ${self.price}")
        
      @classmethod  
      def total_count(cls):
           print(f"total product are {cls.count}")   

      @staticmethod
      def cal_discount(price, discount):
           print(f"price after discount is {price-(price*discount/100)}")       

p1=product("laptop", 50000)
p2=product("mobile", 15000)

p1.info()
p2.info()

p1.cal_discount(50000, 15)
product.total_count()
