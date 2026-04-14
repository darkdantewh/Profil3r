from profil3r.modules.cedula.cedula_ec import CedulaEC
from profil3r.core.colors import Colors


def lookup_cedula_ec(self):
    """
    Consulta el SRI de Ecuador con el numero de cedula provisto,
    imprime los datos encontrados y (si no se dio --profile) popula
    self.items con las partes del nombre para continuar el OSINT.
    """
    print(
        Colors.BOLD + "\n[+] Consultando cedula en el SRI Ecuador..." + Colors.ENDC
    )

    result = CedulaEC(self.cedula_number).buscar()

    if not result["encontrado"]:
        print(Colors.FAIL + "[-] " + result.get("error", "Error desconocido") + Colors.ENDC)
        return

    print(Colors.OKGREEN + Colors.BOLD + "\n[+] Informacion encontrada en el SRI:" + Colors.ENDC)
    print(Colors.BOLD + "   └── Nombre     : " + Colors.ENDC + Colors.OKCYAN + result["nombre"] + Colors.ENDC)
    print(Colors.BOLD + "   └── Cedula     : " + Colors.ENDC + Colors.OKCYAN + result["cedula"] + Colors.ENDC)
    print(Colors.BOLD + "   └── RUC        : " + Colors.ENDC + Colors.OKCYAN + result["ruc"] + Colors.ENDC)
    print(Colors.BOLD + "   └── Estado SRI : " + Colors.ENDC + Colors.OKCYAN + result["estado_sri"] + Colors.ENDC)
    print(
        Colors.WARNING
        + "\n[!] Nota: Fecha de nacimiento y correo electronico no estan disponibles"
        + "\n    en ninguna API publica gratuita de Ecuador (no son datos publicos gubernamentales)."
        + Colors.ENDC
    )

    # Si el usuario no paso --profile, usamos el nombre obtenido del SRI
    # para alimentar el pipeline OSINT de Profil3r
    if not self.items:
        self.items = result["nombre"].lower().split()
        print(
            Colors.BOLD
            + "\n[+] Usando nombre obtenido para busqueda OSINT: "
            + Colors.ENDC
            + Colors.HEADER
            + " ".join(self.items)
            + Colors.ENDC
        )
