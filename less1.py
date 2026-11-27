class Money:
    def __init__(self, whole = 0, cents = 0):
        self.whole = whole
        self.cents = cents

    def _normalize(self):
        self.whole += self.cents // 100
        self.cents = self.cents % 100

    def _addMoney(self, whole, cents):
        self.whole +=  whole
        self.cents += cents
        self._normalize()
    def __str__(self):
        return f"{self.whole}.{self.cents:02d}"


class Product(Money):
    def __init__(self, whole=0, cents=0, name="Товар"):
        super().__init__(whole, cents)
        self.name = name

    def reduce_price(self, whole, cents=0):
        total = self.whole * 100 + self.cents
        delta = whole * 100 + cents
        total -= delta
        if (total < 0):
            total = 0
        self.whole, self.cents = divmod(total, 100)
        
    def __str__(self):
        return f"{self.name}: {self.whole}.{self.cents:02d}"



class Circle:
    def __init__(self, radius = 1.0):
        self.radius = radius


    def length(self):
        return 2 * 3.14 * self.radius

    def __eq__(self, value):
        return self.radius == value.radius

    def __gt__(self, other):
        return self.length() > other.length()

    def __lt__(self, other):
        return self.length() < other.length()

    def __ge__(self, other):
        return self.length() >= other.length()

    def __le__(self, other):
        return self.length() <= other.length()

    def __add__(self, value):
        return Circle(self.radius + value)

    def __sub__(self, value):
        return Circle(max(0, self.radius - value))

    def __iadd__(self, value):
        self.radius += value
        return self

    def __isub__(self, value):
        self.radius = max(0, self.radius - value)
        return self

    def __str__(self):
        return f"Circle(r={self.radius:.2f}, L={self.length()})"



class Airplane:
    def __init__(self, plane_type="Boeing", passengers=0, max_passengers=200):
        self.plane_type = plane_type
        self.passengers = passengers
        self.max_passengers = max_passengers

    def __eq__(self, value):
        return self.plane_type == value.plane_type

    def __ne__(self, value):
        return not self.__eq__(value)

    def __add__(self, n):
        return Airplane(self.plane_type,
                        min(self.max_passengers, self.passengers + n),
                        self.max_passengers)

    def __sub__(self, n):
        return Airplane(self.plane_type,
                        max(0, self.passengers - n),
                        self.max_passengers)

    def __iadd__(self, n):
        self.passengers = min(self.max_passengers, self.passengers + n)
        return self

    def __isub__(self, n):
        self.passengers = max(0, self.passengers - n)
        return self

    def __gt__(self, value):
        return self.max_passengers > value.max_passengers

    def __lt__(self, value):
        return self.max_passengers < value.max_passengers

    def __ge__(self, value):
        return self.max_passengers >= value.max_passengers

    def __le__(self, value):
        return self.max_passengers <= value.max_passengers

    def __str__(self):
        return (f"Airplane({self.plane_type}, "
                f"passengers={self.passengers}/{self.max_passengers})")


class Flat:
    def __init__(self, area=0.0, price=0.0, address=""):
        self.area = area
        self.price = price
        self.address = address

    def __eq__(self, value):
        return self.area == value.area

    def __ne__(self, value):
        return not self.__eq__(value)

    def __gt__(self, value):
        return self.price > value.price

    def __lt__(self, value):
        return self.price < value.price

    def __ge__(self, value):
        return self.price >= value.price

    def __le__(self, value):
        return self.price <= value.price

    def __str__(self):
        return f"Flat({self.address}: {self.area} м², {self.price} грн)"