import requests


class CedulaEC:
    """
    Consulta informacion de personas naturales ecuatorianas via API publica del SRI.

    Datos disponibles publicamente:
      - Nombre completo (razonSocial)
      - Estado del contribuyente (ACTIVO / SUSPENDIDO / etc.)

    Datos NO disponibles en APIs publicas gratuitas:
      - Fecha de nacimiento (solo en sistemas internos del Registro Civil)
      - Correo electronico (no es un dato publico gubernamental)
    """

    SRI_URL = (
        "https://srienlinea.sri.gob.ec"
        "/sri-catastro-sujeto-servicio-internet/rest"
        "/ConsolidadoContribuyente/obtenerPorNumerosRuc"
    )

    def __init__(self, cedula: str):
        self.cedula = cedula.strip()
        # Las cedulas de personas naturales tienen RUC = cedula + "001"
        self.ruc = self.cedula + "001"

    def validar(self) -> bool:
        """
        Valida el numero de cedula ecuatoriana con el algoritmo del modulo 10.
        Solo acepta cedulas de personas naturales (tercer digito 0-5).
        """
        if not self.cedula.isdigit() or len(self.cedula) != 10:
            return False

        provincia = int(self.cedula[:2])
        if provincia < 1 or provincia > 24:
            return False

        tercer_digito = int(self.cedula[2])
        if tercer_digito >= 6:
            return False  # Solo personas naturales

        coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
        total = 0
        for i in range(9):
            valor = int(self.cedula[i]) * coeficientes[i]
            if valor > 9:
                valor -= 9
            total += valor

        digito_verificador = 10 - (total % 10)
        if digito_verificador == 10:
            digito_verificador = 0

        return digito_verificador == int(self.cedula[9])

    def consultar_sri(self) -> dict:
        """
        Consulta la API publica del SRI y retorna datos del contribuyente.
        """
        try:
            response = requests.get(
                self.SRI_URL,
                params={"ruc": self.ruc},
                timeout=10,
                headers={"User-Agent": "Mozilla/5.0"},
            )
            response.raise_for_status()
            data = response.json()

            contribuyente = data.get("contribuyente", {})
            nombre = contribuyente.get("razonSocial", "").strip().title()
            estado = contribuyente.get("estadoContribuyente", "DESCONOCIDO")

            if not nombre:
                return {"encontrado": False, "error": "No se encontro informacion para esta cedula"}

            return {
                "encontrado": True,
                "nombre": nombre,
                "cedula": self.cedula,
                "ruc": self.ruc,
                "estado_sri": estado,
            }

        except requests.exceptions.Timeout:
            return {"encontrado": False, "error": "Tiempo de espera agotado al conectar con el SRI"}
        except requests.exceptions.ConnectionError:
            return {"encontrado": False, "error": "No se pudo conectar con el SRI. Verifique su conexion"}
        except (requests.exceptions.HTTPError, ValueError) as e:
            return {"encontrado": False, "error": "Error en la respuesta del SRI: {}".format(str(e))}

    def buscar(self) -> dict:
        """Punto de entrada principal: valida y consulta."""
        if not self.validar():
            return {
                "encontrado": False,
                "error": "Cedula invalida. Debe tener 10 digitos y pasar el algoritmo de verificacion ecuatoriano",
            }
        return self.consultar_sri()
