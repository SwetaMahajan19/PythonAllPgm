class cat:
    def speak(self):    # Method
        print("Meow")

class dog:
    def speak(self):    # Method
        print("Woof")

animal = [cat(), dog()]        

for i in animal:
    i.speak()