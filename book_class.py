class Book:
    
    def __init__(self, title, author, stock =1):
        self.title = title
        self.author = author
        self.stock = stock
        
    def summary(self):
        print(f"{self.title} by {self.author}")
        #YOU CAN ADD OPTIONAL STOCK = 1 and print AND WONT GET AN ERROR BUT THIS WILL ALWAYS BE STOCK OF 1
        print(f"Stock of {self.title} by {self.author} is {self.stock}")

#BELOW WILL RETURN ERROR BECAUSE MISSING 3RD ARGUMENT - TypeError: Book.__init__() missing 1 required positional argument: 'stock'        
book1 = Book("1984", "George Orwell")
book2 = Book("Data Structure in Python", "John Smith")

book1.summary()
book2.summary()