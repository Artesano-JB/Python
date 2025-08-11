

class Prey:
    def flee(self):
        print("this animal is fleeing")

class Predator:
    def hunt(self):
        print("this animal is hunting")

class Rat(Prey):
    pass

class Cat(Predator):
    pass

class Snake(Prey, Predator):
    def hunt(self): #sobreescribe el hunt original de Predator
        print("This snake is hunting for mice")
    def flee(self):#sobreescribe flee de Prey
        print("This snake is fleeing")
rat = Rat()
cat = Cat()
snake = Snake()
rat.flee()
cat.hunt()
snake.flee()
snake.hunt()