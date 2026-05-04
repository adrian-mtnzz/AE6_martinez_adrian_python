from controller.AnimalController import AnimalController
from view.AnimalView import AnimalView
from utils.utils import scan_int_range, scan_string


def main():
    controller = AnimalController()
    view = AnimalView()

    # Mostrar intro
    view.show_intro()

    while True:
        # Mostrar menu
        view.show_menu()

        # Captura opcion elegida por el usuario
        option = scan_int_range("Selecciona una opcion: ", 1, 7)

        match option:
            case 1: # Listar todos los animales
                controller.get_all_animals()


            case 2: # Buscar animales por especie
                species = scan_string("Introduce la especie: ")
                controller.get_animals_by_species(species)


            case 3: # Agregar un nuevo animal
                # Pedir datos del animal
                name = scan_string("Introduce el nombre: ")
                species = scan_string("Introduce la especie: ")
                # 200 años de maximo por si les da por adoptar una tortuga de las que salen en national geographic :D
                age = scan_int_range("Introduce la edad: ", 0, 200)

                # Llamar a metodo del controller para agregarlo
                controller.add_animal(name, species, age)


            case 4: # Adoptar un animal
                animal_id = scan_int_range("ID del animal: ",1, None)
                controller.adopt_animal(animal_id)


            case 5: # Eliminar un animal
                animal_id = scan_int_range("ID del animal: ",1, None)
                controller.delete_animal(animal_id)


            case 6: # Guardar animales en un archivo CSV
                controller.export_to_csv()


            case 7: # Salir
                print("Cerrando el programa...")
                break

            case _: # Por defecto (no llega nunca por la validacion en option)
                print("Opcion no válida.")


if __name__ == "__main__":
    main()