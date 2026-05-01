# 7-m
class Device:
    def __init__(self, brand, power, warranty):
        self.brand = brand
        self.power = power
        self.warranty = warranty

    def turn_on(self):
        print(f"{self.brand} yoqildi")

class Phone(Device):
    def __init__(self, brand, power, warranty, model, sim_count):
        super().__init__(brand, power, warranty)
        self.model = model
        self.sim_count = sim_count

    def turn_on(self):
        super().turn_on()
        print(f"Model: {self.model}")
        print(f"SIM soni: {self.sim_count}")

    def call(self):
        print("Qo'ng'iroq qilmoqda")

p1 = Phone("Samsung", "220V", "2 yil", "Galaxy S24", 2)
p1.turn_on()
p1.call()
