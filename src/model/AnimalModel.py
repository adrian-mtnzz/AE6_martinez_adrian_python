from src.model.Animal import Animal
from src.utils.db_utils import execute_query, execute_update


class AnimalShelterManager:

    def get_all(self):

        sql = "SELECT id, name, species, age, is_adopted FROM animals"

        # Metodo de db_utils para realizar la consulta
        rows = execute_query(sql)

        # Iterar el resultado del cursor por filas, castear cada elemento a Animal y devolver en formato lista
        return [Animal(*row) for row in rows]



    def get_by_species(self, species):

        # Devolver lista vacia
        if not species or not isinstance(species, str):
            return []

        sql = "SELECT id, name, species, age, is_adopted FROM animals WHERE LOWER(species) = LOWER(%s)"

        # Metodo de db_utils para realizar la consulta
        rows = execute_query(sql, (species,))

        # Iterar el resultado del cursor por filas, castear cada elemento a Animal y devolver en formato lista
        return [Animal(*row) for row in rows]



    def insert_animal(self, name, species, age):

        # Devolver id None
        if not name or not isinstance(name, str):
            return None
        if not species or not isinstance(species, str):
            return None
        if not age or not isinstance(age, int):
            return None

        # Realiza insert con el metodo de db_utils y devolver id o None
        return execute_update(
            "INSERT INTO animals (name, species, age, is_adopted) VALUES (%s, %s, %s, FALSE)",
            (name, species, age),
            return_id=True
        )

    def update_is_adopted_true(self, animal_id):

        # Devolver False
        if not animal_id or not isinstance(animal_id, int):
            return False

        # Realiza update con el metodo de db_utils devuelve las filas afectadas
        affected_rows = execute_update(
            "UPDATE animals SET is_adopted = TRUE WHERE id = %s",
            (animal_id,)
        )

        # Devolver boolean
        return affected_rows == 1

    def delete_animal(self, animal_id):

        # Devolver False
        if not animal_id or not isinstance(animal_id, int):
            return False

        # Realiza delete con el metodo de db_utils devuelve las filas afectadas
        affected_rows = execute_update(
            "DELETE FROM animals WHERE id = %s",
            (animal_id,)
        )

        # Devolver boolean
        return affected_rows == 1

