def scan_int_range(message: str, min_val: int = 0, max_val: int = None) -> int:
    """
    Solicita al usuario un numero entero por teclado y valida que se encuentre
    dentro del rango especificado.

    El proceso se repite hasta que el usuario introduce un valor valido.

    :param message: Mensaje mostrado al usuario para solicitar la entrada
    :param min_val: Valor minimo permitido (incluido)
    :param max_val: Valor maximo permitido (incluido)
    :return: Numero entero valido dentro del rango indicado
    """
    while True:

        try:
            # Captura la entrada, remueve espacios en blanco al principio y final
            # y hace la conversion a integer
            valor = int(input(message).strip())

            # Comprueba que sea mayor o igual que el minimo, y que si existe maximo el valor no lo supere
            if min_val <= valor and (max_val is None or valor <= max_val):
                return valor

            # Si no se encuentra dentro del rango lanza un ValueError
            raise ValueError()

        # Captura el ValueError e informa al usuario antes de pedir de nuevo la entrada
        except ValueError:
            print(f"El valor introducido no es valido, debe ser un numero entero con valor minimo {min_val} "
                  f"{'y valor maximo ' + f'{max_val:.2f}' if max_val is not None else ''}\n")

def scan_string(message: str) -> str:
    """
    Pide una entrada por teclado y la almacena como str.
    :param message: Mensaje mostrado
    :return: str con el valor de la entrada por teclado
    """

    # Bucle para pedir entradas hasta que una sea valida
    while True:
        try:
            # Captura la entrada y remueve espacios en blanco al principio y final
            input_str = input(message).strip()

            # Valida que tenga una longitud minima
            if not input_str or len(input_str) < 2:
                raise ValueError
            break

        except ValueError:
            print("El texto es demasiado corto para ser valido")

    return input_str

