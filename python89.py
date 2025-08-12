class Dog:
    """Represents a dog."""
    species = "Canis familiaris"  # Class variable

    def __init__(self, breed, name):
        """Initializes a Dog object."""
        self.breed = breed  # Instance variable
        self.name = name  # Instance variable

    def __str__(self):
        return f"Name: {self.name}, Breed: {self.breed}, Species: {self.species}"


# Create two dog objects
dog1 = Dog("Golden Retriever", "Buddy")
dog2 = Dog("German Shepherd", "Max")

# Display dog details
print(dog1)
print(dog2)