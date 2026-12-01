# ================================================================================
# Problem 9-1: A class for a shirt with a size and color attribute.
# ================================================================================
class Shirt():
    """Represents a shirt with a size and color attribute."""

    def __init__(self, size, color):
        """Initialize size and color variables/attributes for the shirt."""
        self.size = size
        self.color = color 

    def print_attributes(self):
        """Prints the size and color attributes of the shirt."""
        print("Shirt size: " + self.size)
        print("Shirt color: " + self.color)

# First Instance
shirt_one = Shirt("Small", "Blue")
print(shirt_one.size)
print(shirt_one.color)
shirt_one.print_attributes()

# Second Instance
shirt_two = Shirt("Medium", "Red")
print(shirt_two.size)
print(shirt_two.color)
shirt_two.print_attributes()

# ================================================================================
# Problem 9-2: Modify the Shirt class to add quantity attribute set to 1 by default.
# ================================================================================
class ShirtStock():
    """Represents a shirt with a size, color, and quantity attribute."""

    def __init__(self, size, color, quantity=1):
        """Initialize size, color, and quantity variables/attributes for the shirt."""
        self.size = size
        self.color = color 
        self.quantity = quantity

    def print_attributes(self):
        """Prints the size and color attributes of the shirt."""
        print("Size: " + self.size)
        print("Color: " + self.color)
        print("Quantity: " + str(self.quantity))

    def increase_quantity(self, amount):
        self.quantity += amount

    def decrease_quantity(self, amount):
        self.quantity -= amount

shirt = ShirtStock("Extra Small", "White")
print("\nQuantity: " + str(shirt.quantity))

# Increase three times, using a different number each time.
shirt.increase_quantity(2)
print(shirt.quantity)

shirt.increase_quantity(3)
print(shirt.quantity)

shirt.increase_quantity(4)
print(shirt.quantity)

# Decrease twice, using a different number each time. 
shirt.decrease_quantity(1)
print(shirt.quantity)

shirt.decrease_quantity(3)
print(shirt.quantity)

# ================================================================================
# Problem 9-3: Re-write the shirt class in problem 9-2 to "Clothing" class.
# ================================================================================
class Clothing():
    """Represents a clothing with size, color, and quantity attribute."""

    def __init__(self, size, color, quantity=1):
        """Initialize size, color, and quantity variables/attributes for the shirt."""
        self.size = size
        self.color = color 
        self.quantity = quantity
    
    def print_attributes(self):
        """Prints the size and color attributes of the shirt."""
        print("Size: " + self.size)
        print("Color: " + self.color)
        print("Quantity: " + str(self.quantity))
    
    def increase_quantity(self, amount):
        self.quantity += amount
    
    def decrease_quantity(self, amount):
        self.quantity -= amount

class ShirtInherit(Clothing):
    """Represents a piece of clothing with a size, color, and quantity attribute."""

    def __init__(self, size, color, sleeve_type, message, quantity=1):
        """Initialize the clothing attributes plus sleeve type and message."""
        super().__init__(size, color, quantity)
        self.sleeve_type = sleeve_type
        self.message = message

    def print_message(self):
        """Prints the message on the shirt."""
        print("The message on the shirt is: " + self.message)

shirt = ShirtInherit("Medium", "Black", "Long Sleeve", "Happy Holidays!")

# Call the increase method 
shirt.increase_quantity(100)
print("\nQuantity: " + str(shirt.quantity))

# Print the message on the shirt 
shirt.print_message()

# ================================================================================
# Problem 9-4: Extend the "Clothing" class to a class called "Pants"
# ================================================================================ 
class Pants(Clothing):
    """Represents pants, which are clothing with a fabric type and a style."""  

    def __init__(self, size, color, fabric_type, style, quantity=1):
        """Initialize the clothing attributes plus fabric type and style."""
        super().__init__(size, color, quantity)
        self.fabric_type = fabric_type
        self.style = style

    def print_attributes(self):
        """Prints the clothing attributes plus the fabric and style of the pants."""
        super().print_attributes()
        print("Fabric Type: " + self.fabric_type)
        print("Style: " + self.style)

# Example 
pants = Pants("Small", "Blue", "Denim", "Jeans")
pants.print_attributes()             