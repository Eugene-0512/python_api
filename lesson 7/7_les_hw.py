class Vehicle:
    def __init__(self, make, model, year) -> None:
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        print(f"Це: {self.make}, {self.model}, {self.year} року виробництва")




class Car(Vehicle):
    def __init__(self, make, model, year, fuel_type, colour, model_of_engine):
        super().__init__(make, model, year)
        self.fuel_type = fuel_type
        self.colour = colour
        self.model_of_engine = model_of_engine

    def start_engine(self):
        print(f"Your {self.colour} {self.model} {self.year} year, works at the moment")


    def display_info(self):
        print(f"Це {self.make} {self.model} {self.year} року виробництва, яка працює на {self.fuel_type} паливі")



class Motorcycle(Vehicle):

    def __init__(self, make, model, year, number_of_wheels, hp):
        super().__init__(make, model, year)
        self.number_of_wheels = number_of_wheels
        self.hp = hp

    def start_engine(self):
        print(f"Your {self.make} {self.model}, runs very cool")

    def display_info(self):
        print(f"Це {self.make} {self.model}, {self.year} року виробництва, який має {self.hp} конячок Б та має {self.number_of_wheels} колеса")


class Truck(Vehicle):
    def __init__(self, make, model, year, hp, fuel_type, max_weight):
        super().__init__(make, model, year)
        self.fuel_type = fuel_type
        self.max_weight = max_weight
        self.hp = hp

    def start_engine(self):
        print(f"Your {self.make} ready to ride")

    def display_info(self):
        print(f"Це {self.make} {self.model}, {self.year} року виробництва, який має {self.hp}  кінських сил, працює на {self.fuel_type}, та оже тягнути {self.max_weight} T, ")

#{self.year} year and {self.hp} hp Harley-Davidson Model C, 1930 year and 8 hp runs very cool



car1 = Car("Mitsubishi", "Lancer Evo", 2002, "98 Gasoline", "Yellow", "VR4")
car1.start_engine()

motorcycle1 = Motorcycle("Harley-Davidson", "Model C", 1930, 2,8)
motorcycle1.start_engine()

truck1 = Truck("Volvo", "FM", "2023", "500", "дизелі", "100")
truck1.start_engine()


vhelies = [car1, motorcycle1, truck1]
for v in vhelies:
    v.display_info()


