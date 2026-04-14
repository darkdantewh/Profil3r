import argparse
import sys

# Usage :  profil3r.py [-h] -p PROFILE [PROFILE ...] | -c CEDULA
# Parse arguments from the command line using argparse
def parse_arguments(self):
    parser = argparse.ArgumentParser(
        description='Profil3r is an OSINT tool that allows you to find the differents social accounts, domains and emails used by a person'
    )

    parser.add_argument(
        '-p', '--profile',
        required=False,
        nargs='+',
        help="parts of the username that you are looking for, e.g. : john doe"
    )
    parser.add_argument(
        '-c', '--cedula',
        required=False,
        help="numero de cedula ecuatoriana (10 digitos) para consultar el SRI y continuar busqueda OSINT"
    )

    args = parser.parse_args()

    if not args.profile and not args.cedula:
        parser.error("Se requiere al menos uno de los argumentos: --profile (-p) o --cedula (-c)")

    # Items passed from the command line (may be populated later by cedula lookup)
    self.items = args.profile or []
    self.cedula_number = args.cedula