class Organism:
    alive = True

class Animal(Organism): #inheritance:
    def eat(self):
        print("This animal is eating")
    def sleep(self):
        print("This animal is sleeping")

class Rabbit(Animal):  # multi-level inheritance:Rabbit hereda todo lo que tiene Animal,
                       # que a su vez hereda todo lo de Organism
    #child class: Rabbit
    #parent class: Animal
    #grandparent class: Organism
    def run(self):
        print("this rabbit is running")

class Fish(Animal):
    def swim(self):
        print("this fish is swimming")

class Hawk(Animal):
    def fly(self):
        print("this hawk is flying")

rabbit = Rabbit()
fish = Fish()
hawk = Hawk()

print(rabbit.alive)
#fish.eat()
#hawk.sleep()
#rabbit.run()
#fish.swim()
#hawk.fly()