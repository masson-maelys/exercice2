"""Module permettant de vérifier si un nombre est premier
et d'afficher tous les nombres premiers inférieurs à 100.
"""

from math import sqrt


def isprime(p):
    """Vérifie si un entier p est un nombre premier.

    Args:
        p (int): Nombre entier à tester.

    Returns:
        bool: True si p est premier, False sinon.
    """
    if p <= 1:
        return False

    for i in range(2, int(sqrt(p)) + 1):
        if p % i == 0:
            return False
    return True


def main():
    """Affiche les nombres premiers inférieurs à 100."""
    for n in range(100):
        if isprime(n):
            print(n, end=", ")
    print()  # Retour à la ligne après la liste


if __name__ == "__main__":
    main()
