class AnimalView:

    def show_animals(self, animals_list):
        if not animals_list:
            print("No hay animales para mostrar")
            return

        print("\n=== LISTA DE ANIMALES ===\n")

        # Cabecera de las columnas
        print("-" * 67)
        print(f"| {'ID':<5} | {'Nombre':<15} | {'Especie':<15} | {'Edad':<6} | {'Adoptado':<10} |")
        print("-" * 67)

        # Registros
        for animal in animals_list:
            print(f"| {animal.id:<5} | {animal.name:<15} | {animal.species:<15} | {animal.age:<6} | {str(animal.is_adopted):<10} |")

        print("-" * 67 + "\n")


    def show_intro(self):
        print(f"""{"\n" * 5}
  ___===============================================================__
 /  /              GESTOR DEL REFUGIO DE ANIMALES                 /  /
/__===============================================================__/         
        """)


    def show_menu(self):
        print("""\n\n
#======================================
#      OPERACIONES DISPONIBLES        #
#======================================

1. Listar todos los animales
2. Buscar animales por especie
3. Agregar un nuevo animal
4. Adoptar un animal
5. Eliminar un animal
6. Guardar animales en un archivo CSV
7. Salir

""")

    def show_message(self, message):
        print(message)