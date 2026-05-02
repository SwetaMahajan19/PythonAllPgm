class Dog:
    def __init__(self,name,breed):
     self.name=name
     self.breed=breed

    def bark(self):
        print(f"{self.name}sayd woof!")

  # Create object
gog2=Dog("she","abcd")
# Call method
gog2.bark()