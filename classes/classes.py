class human:
    def __init__(self, name,email,age):
        self.name = name
        self.email = email
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name}."

    def contact_info(self):
        return f"My email is {self.email}."



    