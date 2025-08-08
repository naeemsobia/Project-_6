class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def bark(self):
        print(f"{self.name} is barking!")

if __name__ == "__main__":
    my_dog = Dog("Tommy" , "Bulldog")
    my_dog.bark()