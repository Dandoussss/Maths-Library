
import math

# MATEMATICKÉ FUNKCE

def power(base, exponent):          # Definice funkce (co se vůbec má provést)
    """Vypočítá mocninu čísla"""
    result = 1
    for _ in range(exponent):
        result *= base              # Tělo funkce (to co se provede)
    return result                   # Vrací výsladek zpět do prorgamu


def factorial(n):
    """Vypočítá faktoriál čísla"""
    if n < 0:
        return None

    result = 1
    for i in range(1, n + 1):
        result *= i

    return result


def gcd(a, b):
    """Najde největší společný dělitel"""
    while b:
        a, b = b, a % b
    return a


def is_prime(n):
    """Ověří, zda je číslo prvočíslo"""
    if n <= 1:
        return False

    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False

    return True


def quadratic_roots(a, b, c):
    """Spočítá kořeny kvadratické rovnice"""
    d = b**2 - 4*a*c

    if d < 0:
        return None

    x1 = (-b + math.sqrt(d)) / (2*a)
    x2 = (-b - math.sqrt(d)) / (2*a)

    return x1, x2


def circle_area(radius):
    """Vypočítá obsah kruhu"""
    return math.pi * radius**2


# AUTOMATICKÉ TESTOVÁNÍ


def run_tests():
    print("\n====== SMART MATH LIBRARY TEST ======\n")

    print("POWER TEST: 2^5 =", power(2, 5))

    print("FACTORIAL TEST: 6! =", factorial(6))

    print("GCD TEST: gcd(48, 18) =", gcd(48, 18))

    print("PRIME TEST: 29 is prime =", is_prime(29))

    print("QUADRATIC TEST: x² - 3x + 2 =", quadratic_roots(1, -3, 2))

    print("CIRCLE AREA TEST: r = 5 =", round(circle_area(5), 2))

    print("\n====== TEST COMPLETE ======\n")



# SPUŠTĚNÍ PROGRAMU

if __name__ == "__main__":
    run_tests()
