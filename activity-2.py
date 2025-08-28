class Animal:
    def __init__(self, name):
        self.name = name

    def move(self):
        # generic method to be overridden
        print(f"{self.name} moves in some way.")


class Dog(Animal):
    def move(self):
        print(f"{self.name} is running")


class Bird(Animal):
    def move(self):
        print(f"{self.name} is flying")


class Fish(Animal):
    def move(self):
        print(f"{self.name} is swimming")


# --- Usage ---
animals = [
    Dog("Bosco"),
    Bird("Tweety"),
    Fish("Nemo")
]

for a in animals:
    a.move()   # same method name, different behavior (polymorphism)
