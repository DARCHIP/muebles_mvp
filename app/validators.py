def validar_texto_requerido(valor: str, campo: str) -> str:
    valor = (valor or "").strip()
    if not valor:
        raise ValueError(f"El campo '{campo}' es obligatorio")
    return valor


def validar_precio(valor: str) -> float:
    try:
        precio = float(valor)
    except ValueError as exc:
        raise ValueError("El precio debe ser numérico") from exc

    if precio <= 0:
        raise ValueError("El precio debe ser mayor a 0")
    return precio


def validar_stock(valor: str) -> int:
    try:
        stock = int(valor)
    except ValueError as exc:
        raise ValueError("El stock debe ser un número entero") from exc

    if stock < 0:
        raise ValueError("El stock no puede ser negativo")
    return stock


def validar_cantidad(valor: str) -> int:
    try:
        cantidad = int(valor)
    except ValueError as exc:
        raise ValueError("La cantidad debe ser un número entero") from exc

    if cantidad <= 0:
        raise ValueError("La cantidad debe ser mayor a 0")
    return cantidad