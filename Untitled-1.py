class Pet:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"{self.name} говорит: Привет! Рад тебя видеть 🐾")

# создаём питомца
my_pet = Pet("Барсик")

# питомец здоровается
my_pet.greet()