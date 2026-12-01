# CS3 Pair Assessment: Fare System
# Authors: Xian Tristan L. Liza, Samuel R. Aldea
# Section: 9-Lithium

from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Abstract base class for every public vehicle."""

    def __init__(self, plate_number, capacity):
        self.__plate_number = plate_number
        self.__capacity = capacity
        self._capacity = capacity

    def get_plate_number(self):
        return self.__plate_number

    def set_plate_number(self, plate_number):
        self.__plate_number = plate_number

    def get_capacity(self):
        return self._capacity

    def set_capacity(self, capacity):
        if type(capacity) is int and capacity > 0:
            self._capacity = capacity
        else:
            print("Invalid capacity.")

    @abstractmethod
    def compute_fare(self, distance_km):
        pass

    @abstractmethod
    def describe(self):
        pass

# ===== Jeepney class (Developer A) =====

class Jeepney(Vehicle):
    def __init__(self, plate_number, capacity, route):
        super().__init__(plate_number, capacity)
        self._route = route

    def get_route(self):
        return self._route

    def set_route(self, route):
        self._route = route

    def compute_fare(self, distance_km):
        if distance_km <= 4:
            return round(13.00, 2)
        return round(13.00 + (distance_km - 4) * 1.80, 2)

    def describe(self):
        return f"Jeepney {self.get_plate_number()} | Route: {self._route}  Seats: {self.get_capacity()}"

# ===== Tricycle class (Developer B) =====

class Tricycle(Vehicle):
    def __init__(self, plate_number, capacity, barangay):
        super().__init__(plate_number, capacity)
        self.__barangay = barangay

    def get_barangay(self):
        return self.__barangay

    def set_barangay(self, barangay):
        self.__barangay = barangay

    def compute_fare(self, distance_km):
        if distance_km <= 2:
            return 20.00
        else:
            return round(20.00 + (distance_km - 2) * 5.00, 2)

    def describe(self):
        return f"Tricycle {self.get_plate_number()} | Barangay: {self.__barangay} | Seats: {self.get_capacity()}"

# ===== Test code (Part 6 only) =====

jeep = Jeepney("NXT 4521", 22, "Cubao - Quiapo")
trike = Tricycle("TRX 108", 3, "San Isidro")

print(jeep.describe())
print(f"Jeepney fare, 3 km: {jeep.compute_fare(3):.2f}")
print(f"Jeepney fare, 10 km: {jeep.compute_fare(10):.2f}")

print(trike.describe())
print(f"Tricycle fare, 2 km: {trike.compute_fare(2):.2f}")
print(f"Tricycle fare, 5 km: {trike.compute_fare(5):.2f}")