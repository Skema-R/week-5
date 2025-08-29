# Base class
class Superhero:
    def __init__(self, name, power, origin):
        self.name = name
        self.power = power
        self.origin = origin

    def introduce(self):
        print(f"I am {self.name} from {self.origin}, and I wield the power of {self.power}!")

    def use_power(self):
        print(f"{self.name} uses {self.power}!")

# Subclass with encapsulation
class FlyingHero(Superhero):
    def __init__(self, name, power, origin, altitude_limit):
        super().__init__(name, power, origin)
        self.__altitude_limit = altitude_limit  # Private attribute

    def fly(self):
        print(f"{self.name} takes off and flies up to {self.__altitude_limit} meters!")

    def get_altitude_limit(self):
        return self.__altitude_limit

# Create instances
hero1 = Superhero("Voltman", "Electric Shock", "Neon City")
hero2 = FlyingHero("Skyblade", "Wind Slash", "Cloud Haven", 5000)

# Use methods
hero1.introduce()
hero1.use_power()

hero2.introduce()
hero2.use_power()
hero2.fly()
print(f"Altitude limit: {hero2.get_altitude_limit()} meters")
