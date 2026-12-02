r"""
charfun.py
Funciones para determinar si una cadena es palíndroma.
Ultima Modificación. 01/12/2026
Autor. Gregorio Coronado Morón
Modificado por. Ezequiel Vargas Berrocal
Dependencias. Unicodedata
"""
import unicodedata


def quitarTildes(texto):
    resultado = ""
    for char in texto:
        # La ñ es una letra distinta de la n, así que no se le quita la virgulilla
        if char in "ñÑ":
            resultado += char
        else:
            # NFD separa la letra de su tilde o diéresis; las marcas ("Mn") se descartan
            for parte in unicodedata.normalize("NFD", char):
                if unicodedata.category(parte) != "Mn":
                    resultado += parte
    return resultado


def esPalindromo(cadena):
    """
    Función que verifica si una cadena es palíndroma.
    Ignora espacios, signos de puntuación, mayúsculas, tildes y diéresis.
    Devuelve False si no recibe un texto o si el texto no tiene letras ni números.
    """
    if not isinstance(cadena, str):
        return False

    cadena_limpia = ''.join(char.lower() for char in quitarTildes(cadena) if char.isalnum())

    if cadena_limpia == "":
        return False

    # Comparar la cadena limpia con su reverso
    return cadena_limpia == cadena_limpia[::-1]
