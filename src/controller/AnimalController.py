from src.model.AnimalModel import AnimalShelterManager
from src.view.AnimalView import AnimalView
from csv import writer

class AnimalController:

    # Constructor inicializa las vistas y el modelo
    def __init__(self):
        self.manager = AnimalShelterManager()
        self.view = AnimalView()

    # Obtener todos los animales
    def get_all_animals(self):
        animals = self.manager.get_all()
        self.view.show_animals(animals)

    # Obtener todos los animales de una especie
    def get_animals_by_species(self, species):
        animals = self.manager.get_by_species(species)
        self.view.show_animals(animals)

    # Agregar un nuevo animal
    def add_animal(self, name, species, age):
        animal_id = self.manager.insert_animal(name, species, age)

        # Elige la vista en funcion del resultado devuelto por el insert
        if animal_id:
            self.view.show_message(f"Animal creado correctamente con ID: {animal_id}")
        else:
            self.view.show_message("Error al crear el animal.")

    # Establecer el campo is_adopted de un animal a True
    def adopt_animal(self, animal_id):
        success = self.manager.update_is_adopted_true(animal_id)

        # Elige la vista en funcion del resultado devuelto por el update
        if success:
            self.view.show_message("Animal adoptado correctamente.")
        else:
            self.view.show_message("No se pudo adoptar el animal.")

    # Eliminar un animal
    def delete_animal(self, animal_id):
        success = self.manager.delete_animal(animal_id)

        # Elige la vista en funcion del resultado devuelto por el delete
        if success:
            self.view.show_message("Animal eliminado correctamente.")
        else:
            self.view.show_message("No se pudo eliminar el animal.")

    # Exportar a fichero csv
    def export_to_csv(self):
        # Obtener todos los animales
        animals = self.manager.get_all()

        # Abrir conexion con un nuevo fichero, gestiona el cierre automaticamente
        with open("animals.csv", "w", newline="") as file:

            # Crear el writer
            csv_writer = writer(file)

            # Escribir cabeceras de los campos
            csv_writer.writerow(["id", "name", "species", "age", "adopted"])

            # Iterar animales de la lista y escribir sus datos en la siguiente linea del csv
            for a in animals:
                csv_writer.writerow([a.id, a.name, a.species, a.age, a.is_adopted])

        # Mostrar vista con mensaje
        self.view.show_message("Archivo CSV generado correctamente.")