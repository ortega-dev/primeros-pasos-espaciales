# Mi presentación como futuro ingeniero-astronauta
#!/usr/bin/env python3
"""
Mi primer programa espacial
Autor: Edgar Ortega
Fecha: 2 de Febrero del 2026
Descripción: Me presento al mundo mientras aprendo git y programación
"""

def presentarme():
    """Función que me presenta al mundo espacial"""
    nombre = "Edgar Ortega"
    pais = "Panamá"
    sueno = "ser ingeniero-astronauta"

    print("=" * 50)
print("PRESENTACIÓN ESPACIAL".center(50))
print("=" * 50)
print(f"Hola, mundo! Soy Edgar Ortega.")
print(f"vengo de Panamá y tengo un sueño:")
print(f"Ser Ingeniero-Astronauta")
print("\nEste es mi primer programa en GitHUb.")
print("el viaje de mil millones de millas comienza con un solo paso...")
print("=" * 50)

# Un pequeño dato astronomico
distancia_tierra_luna = 384400 # km
print(f"\n Dato curioso: la luna esta a {distancia_tierra_luna:,} km de la tierra.")
print("¡Y yo quiero recorrerlos!")

if __name__ == "__main__":
    presentarme()