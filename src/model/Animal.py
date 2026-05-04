class Animal:
    def __init__(self, id: int, name: str, species: str, age: int, is_adopted: bool):
        self.__id = id
        self.__name = name
        self.__species = species
        self.__age = age
        self.__is_adopted = is_adopted


    # GETTERS
    @property
    def id(self):
        return self.__id

    @property
    def name(self):
        return self.__name

    @property
    def species(self):
        return self.__species

    @property
    def age(self):
        return self.__age

    @property
    def is_adopted(self):
        return self.__is_adopted

    # SETTERS
    @name.setter
    def name(self, name):
        self.__name = name

    @species.setter
    def species(self, species):
        self.__species = species

    @age.setter
    def age(self, age):
        self.__age = age

    @is_adopted.setter
    def is_adopted(self, is_adopted):
        self.__is_adopted = is_adopted


    def __str__(self):
        return f"{self.id} {self.name} ({self.species}) {self.age} years old"