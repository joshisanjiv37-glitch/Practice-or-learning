class student:
    def __init__(self, name, marks):
        self.name=name
        self.marks=marks
        def __str__(self):
            return f"{self.name} got {self.marks}"
        s = student("sanjiv", 80)
        print(s)
        
