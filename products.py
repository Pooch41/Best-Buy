def validate_name(name: str) -> str:
    """Validates that name is not empty."""
    if len(name.strip()) < 1:
        raise ValueError
    return name

def validate_price(name: str, price: float) -> float:
    """Validates that price is not zero or under."""
    valid_price = round(float(price), 2)
    if valid_price < 0.01:
        raise ValueError
    return valid_price


def validate_quantity(name: str, quantity: int) -> int:
    """Validates that quantity is not below zero."""
    valid_quantity = int(quantity)
    if valid_quantity < 0:
        raise ValueError
    return valid_quantity


class Product:
    def __init__(self, name: str, price: float, quantity: int) -> None:
        self.name = validate_name(name)
        self.price = validate_price(self.name, price)
        self.quantity = validate_quantity(self.name, quantity)
        self.active = True

    def deactivate(self) -> None:
        """Sets object as inactive."""
        self.active = False

    def activate(self) -> None:
        """Sets object as active."""
        self.active = True

    def get_quantity(self) -> int:
        """Gets quantity of object."""
        return self.quantity

    def is_active(self) -> bool:
        """Gets activity status of object."""
        return self.active

    def set_quantity(self, quantity: int) -> None:
        """RECEIVES: Quantity
        Sets the difference between quantity currently, minus quantity provided.
        Disables if quantity 0. Does not go below 0."""
        self.quantity = validate_quantity(self.name, quantity)
        if self.quantity == 0:
            self.deactivate()
        elif not self.is_active and self.quantity > 0:
            self.activate()

    def show(self) -> str:
        """Prints status."""
        return f"\t-> {self.name}, Price: {self.price}, Quantity: {self.quantity}"

    def buy(self, quantity):
        """RECEIVES: Quantity
        Subtracts quantity from total,
        RETURNS: price of purchase."""
        quantity = validate_quantity(self.name, quantity)
        if (self.get_quantity() - quantity) < 0:
            raise ValueError
        else:
            new_quantity = self.get_quantity() - quantity
            self.set_quantity(new_quantity)
            return self.price * quantity
