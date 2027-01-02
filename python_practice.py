# class student:
#     def __init__(self, name, marks):
#         self.name=name
#         self.marks=marks
#         def __str__(self):
#             return f"{self.name} got {self.marks}"
#         s = student("sanjiv", 80)
#         print(s)


# class Book:
#     def __init__(self, title, price):
#         pass
#     def __str__(self):
#         pass
# b = Book("Python", 500)
# print(b)

# class Book:
#     def __init__(self, title, price):
#         self.title = title      
#         self.price = price      

#     def __str__(self):
#         return f"{self.title} costs {self.price}"


# b = Book("Python", 500)
# print(b)                       


# class money:
#     def __init(self, amount):
#         self.amount = amount
#         def __add__(self, other):
#             pass
#         total = money(100) + money(50)
#         print(total.amount)

# class Team:
#     def __init__(self, players):
#         self.players = players
#         def __len__(self):
#             return len(self.players)
#         t = Team(["sanjiv", "sita", "hari"])
#         print(len(t))


# class money:
#     def __init__(self, amount):
#         self.amount = amount
#         def __add__(self, other):
#             return money(self.amount + other.amount)
#         total = money(100) + money(50)
#         print(total.amount)


class Animal:
    def __init__(self, name):
        self.name = name
        class Dog(Animal):
            pass
        d = Dog("Tommy")
        print(d.name)
        print(d. sound())


        