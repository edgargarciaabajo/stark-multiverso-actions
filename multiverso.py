# STARK MULTIVERSO
# Sistema de gestión de héroes

universos = {
    "Tierra-616": ["Iron Man", "Thor", "Hulk"],
    "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
    "Tierra-199999": ["Spider-Man", "Ant-Man"],
    "Tierra-120703": ["Spider-Man", "Gwen Stacy"],
    "Tierra-Mística": ["Doctor Strange", "Wong", "Clea"],
    "Tierra-Arácnida": ["Miles Morales", "Spider-Gwen"],
    "Tierra-Asgard": ["Thor", "Valkyrie", "Korg"]
}


def obtener_heroes(universo):
    """Devuelve los héroes de un universo."""
    return universos.get(universo, [])


def contar_heroes(universo):
    """Cuenta cuántos héroes tiene un universo."""
    return len(obtener_heroes(universo))


def agregar_heroe(universo, heroe):
    """Incorpora un héroe a un universo."""
    if universo not in universos:
        universos[universo] = []
    if heroe not in universos[universo]:
        universos[universo].append(heroe)
    return universos[universo]


def existe_heroe(universo, heroe):
    """Comprueba si un héroe existe en un universo."""
    return heroe in obtener_heroes(universo)


def transferir_heroe(origen, destino, heroe):
    """Traslada un héroe de un universo a otro sin duplicarlo.

    Devuelve True si se realiza el traslado y False si no es posible
    (mismo universo o el héroe no existe en el universo de origen).
    """
    if origen == destino:
        return False
    if not existe_heroe(origen, heroe):
        return False
    universos[origen].remove(heroe)
    agregar_heroe(destino, heroe)
    return True


if __name__ == "__main__":
    print("=== SISTEMA STARK MULTIVERSO ===")
    for nombre in universos:
        print(f"{nombre}: {contar_heroes(nombre)} héroes")
