# Lista de contactos
contactos = []


class Contacto:
    """Representa un contacto de la agenda."""

    def __init__(self, nombre, telefono, correo):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo

    def __str__(self):
        return f"Nombre: {self.nombre}, Teléfono: {self.telefono}, Correo: {self.correo}"


def validar_datos(nombre, telefono, correo):
    """Devuelve un mensaje de error si algún dato es inválido, o None si todo está bien."""
    if nombre == "":
        return "El nombre no puede estar vacío."
    if not telefono.isdigit():
        return "El teléfono debe contener solo números."
    if len(telefono) < 7 or len(telefono) > 15:
        return "El teléfono debe tener entre 7 y 15 dígitos."
    if "@" not in correo or "." not in correo:
        return "El correo no es válido (debe tener @ y un punto)."
    return None


def buscar_exacto(nombre):
    """Busca un contacto por nombre exacto (sin importar mayúsculas). Devuelve el contacto o None."""
    for c in contactos:
        if c.nombre.lower() == nombre.lower():
            return c
    return None


def agregar_contacto(nombre, telefono, correo):
    """Agrega un contacto. Devuelve (True/False, mensaje)."""
    error = validar_datos(nombre, telefono, correo)
    if error:
        return False, error
    if buscar_exacto(nombre):
        return False, "Ya existe un contacto con ese nombre."
    contactos.append(Contacto(nombre, telefono, correo))
    return True, "Contacto agregado."


def eliminar_contacto(nombre):
    """Elimina un contacto por nombre. Devuelve True si lo eliminó, False si no existe."""
    c = buscar_exacto(nombre)
    if c is None:
        return False
    contactos.remove(c)
    return True


def buscar_contacto(texto):
    """Devuelve una lista con los contactos cuyo nombre contiene el texto."""
    resultados = []
    for c in contactos:
        if texto.lower() in c.nombre.lower():
            resultados.append(c)
    return resultados


def editar_contacto(nombre, nuevo_telefono, nuevo_correo):
    """Edita teléfono y/o correo. Si un campo viene vacío, se conserva el valor actual."""
    c = buscar_exacto(nombre)
    if c is None:
        return False, "Contacto no encontrado."
    telefono = nuevo_telefono if nuevo_telefono else c.telefono
    correo = nuevo_correo if nuevo_correo else c.correo
    error = validar_datos(c.nombre, telefono, correo)
    if error:
        return False, error
    c.telefono = telefono
    c.correo = correo
    return True, "Contacto actualizado."


def lista():
    """Devuelve los contactos ordenados alfabéticamente por nombre."""
    return sorted(contactos, key=lambda c: c.nombre.lower())
