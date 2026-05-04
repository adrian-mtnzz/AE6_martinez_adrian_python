from src.utils.connection import create_connection


def execute_query(query, params=None):
    # Establecer conexion
    connection = create_connection()

    # Devolver lista vacia si no hay conexion
    if not connection:
        return []

    # Inicializar a None el cursor
    cursor = None

    try:
        # Establecer el cursor
        cursor = connection.cursor()

        # Ejecutar la sentencia
        cursor.execute(query, params or ())

        # Devolver las filas del resultset
        return cursor.fetchall()

    except Exception as e:
        print(f"Error al realizar la consulta: {e}")
        return []

    finally:
        # Cerrar el cursor y la conexion
        if cursor:
            cursor.close()
        connection.close()


def execute_update(query, params=None, return_id=False):
    # Establecer conexion
    connection = create_connection()

    # Devolver lista vacia si no hay conexion
    if not connection:
        return None if return_id else False

    # Inicializar a None el cursor
    cursor = None

    try:
        # Establecer el cursor
        cursor = connection.cursor()

        # Ejecutar la sentencia
        cursor.execute(query, params or ())

        # Realizar commit de la transaccion
        connection.commit()

        # Devolver id del registro afectado si return_id es True
        if return_id:
            return cursor.lastrowid

        # Devolver filas afectadas
        return cursor.rowcount

    except Exception as e:
        print(f"Error en la operacion: {e}")

        # Si habia return_id en los parametros devolver None
        return None if return_id else False

    finally:
        # Cerrar el cursor y la conexion
        if cursor:
            cursor.close()
        connection.close()