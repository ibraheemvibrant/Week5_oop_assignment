# -------------------------------
# Week 5 Assignment - Object-Oriented Programming (OOP)
# Power Learn Project
# -------------------------------

# Assignment 1: Design Your Own Class

# Parent class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def phone_info(self):
        return f"Smartphone Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB"


# Child class using Inheritance
class AndroidPhone(Smartphone):
    def __init__(self, brand, model, storage, android_version):
        super().__init__(brand, model, storage)
        self.android_version = android_version

    # Polymorphism: overriding method
    def phone_info(self):
        return (
            f"Android Phone Brand: {self.brand}, Model: {self.model}, "
            f"Storage: {self.storage}GB, Android Version: {self.android_version}"
        )


# Assignment 2: Polymorphism Challenge

class Vehicle:
    def move(self):
        pass


class Car(Vehicle):
    def move(self):
        print("Car is driving 🚗")


class Plane(Vehicle):
    def move(self):
        print("Plane is flying ✈️")


# -------------------------------
# Program Execution
# -------------------------------

phone1 = Smartphone("Samsung", "Galaxy A14", 128)
phone2 = AndroidPhone("Tecno", "Spark 10", 128, "Android 13")

print(phone1.phone_info())
print(phone2.phone_info())

print("\n--- Polymorphism Demo ---")

vehicles = [Car(), Plane()]

for v in vehicles:
    v.move()
