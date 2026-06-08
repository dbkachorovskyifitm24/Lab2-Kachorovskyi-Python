class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def start_engine(self):
        return "Двигун транспортного засобу запущено."

    def __str__(self):
        return f"{self.brand} {self.model}"

class Car(Vehicle):
    def __init__(self, brand, model, num_doors):
        super().__init__(brand, model)
        self.num_doors = num_doors

    def start_engine(self):
        return f"Автомобіль {self.brand} заводить двигун."

class Motorcycle(Vehicle):
    def __init__(self, brand, model, has_sidecar):
        super().__init__(brand, model)
        self.has_sidecar = has_sidecar

    def start_engine(self):
        return f"Мотоцикл {self.brand} заводиться."

class ElectricScooter(Vehicle):
    def __init__(self, brand, model, battery_level):
        super().__init__(brand, model)
        self.battery_level = battery_level

    def start_engine(self):
        return f"Електросамокат {self.brand} вмикається (заряд: {self.battery_level}%)."

def main():
    vehicles = [
        Car("Toyota", "Camry", 4),
        Motorcycle("Harley-Davidson", "Street 750", False),
        ElectricScooter("Xiaomi", "Pro 2", 85)
    ]

    for v in vehicles:
        print(f"[{v}] -> {v.start_engine()}")

    car_obj = vehicles[0]
    print(f"\nЧи є car_obj екземпляром Car? -> {isinstance(car_obj, Car)}")
    print(f"Чи є car_obj екземпляром Vehicle? -> {isinstance(car_obj, Vehicle)}")
    print(f"Чи є ElectricScooter підкласом Vehicle? -> {issubclass(ElectricScooter, Vehicle)}")
    print(f"Чи є Motorcycle підкласом Car? -> {issubclass(Motorcycle, Car)}")

if __name__ == "__main__":
    main()