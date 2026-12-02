r"""
test_charfun.py
Pruebas unitarias de la función esPalindromo del fichero charfun.py.
Ejecución (desde la carpeta del proyecto):  python -m unittest discover -v
"""
import unittest

from src.texto.charfun import esPalindromo


class TestEsPalindromo(unittest.TestCase):

    # Cada caso es una pareja (valor de entrada, resultado esperado).
    # Para añadir más pruebas basta con añadir una línea a la lista correspondiente.

    CASOS_PALINDROMOS = [
        ("Ana", True),
        ("a", True),
        ("Anita lava la tina", True),
        ("Somos o no somos", True),
        ("Dábale arroz a la zorra el abad", True),   # tildes
        ("¿Acaso hubo búhos acá?", True),           # tildes y signos de interrogación
        ("Sé verlas al revés", True),
        ("¡Oso!", True),                            # signos de exclamación
        ("RECONOCER", True),                        # mayúsculas
        ("12321", True),                            # números
        ("Pingüino oniügnip", True),                # diéresis
    ]

    CASOS_NO_PALINDROMOS = [
        ("Hola", False),
        ("Python", False),
        ("ab", False),
        ("12345", False),
        ("Anita lava la tinas", False),
        ("Ñaña", False),     # la ñ no se convierte en n: "ñaña" al revés es "añañ"
    ]

    CASOS_LIMITE = [
        ("", False),         # cadena vacía
        ("   ", False),      # solo espacios
        ("¿?¡!.,", False),   # solo signos de puntuación
    ]

    CASOS_TIPO_INCORRECTO = [
        (None, False),
        (12321, False),      # un número, no un texto
        (["a"], False),      # una lista
        (3.14, False),
        (True, False),
    ]

    def comprobarCasos(self, casos):
        """Ejecuta esPalindromo con cada caso y compara con el resultado esperado."""
        for entrada, esperado in casos:
            # subTest hace que, si falla un caso, se sigan probando los demás
            with self.subTest(entrada=entrada):
                # Si esPalindromo lanza una excepción, el test lo indica como fallo
                # en lugar de detenerse con un error
                try:
                    resultado = esPalindromo(entrada)
                except Exception as error:
                    self.fail("esPalindromo(" + repr(entrada) + ") lanzó una excepción: "
                              + type(error).__name__ + ": " + str(error))
                self.assertEqual(resultado, esperado)

    def test_frases_palindromas(self):
        self.comprobarCasos(self.CASOS_PALINDROMOS)

    def test_frases_no_palindromas(self):
        self.comprobarCasos(self.CASOS_NO_PALINDROMOS)

    def test_cadenas_vacias_o_sin_letras(self):
        self.comprobarCasos(self.CASOS_LIMITE)

    def test_tipos_incorrectos(self):
        self.comprobarCasos(self.CASOS_TIPO_INCORRECTO)

    def test_no_modifica_la_cadena(self):
        frase = "Dábale arroz a la zorra el abad"
        esPalindromo(frase)
        self.assertEqual(frase, "Dábale arroz a la zorra el abad")


if __name__ == "__main__":
    unittest.main()