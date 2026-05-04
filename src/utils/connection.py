from mysql import connector
from mysql.connector import Error
from src.config.config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME


def create_connection():
    """ Metodo que crea y devuevle una conexion a la base de datos """
    try:
        connection = connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
        )

        if connection.is_connected():
            print(f"Conexion establecida correctamente a la BDD: {DB_NAME}")
            return connection

    except Error as e:
        print(f"Error de conexion con la base de datos: {e}")
        return None
