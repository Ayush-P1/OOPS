class animal():
    def __init__(self,name):
        self.name=name
    def speak(self):
        pass
class dog(animal):
    def speak( self):
        print("Bow Bow")

class cat(animal):
    def speak(self):
        print("meow meow")

tommy = dog("tommy")
whishkers= cat("whishkers")

tommy.speak()
whishkers.speak()

