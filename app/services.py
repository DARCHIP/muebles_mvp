from app.db import db
from app.models import AuditLog, Cliente, Producto, Venta


def registrar_auditoria(entidad: str, accion: str, detalle: str) -> None:
    log = AuditLog(entidad=entidad, accion=accion, detalle=detalle)
    db.session.add(log)
    db.session.commit()


def crear_producto(nombre: str, precio: float, stock: int) -> Producto:
    existente = Producto.query.filter_by(nombre=nombre).first()
    if existente:
        raise ValueError("Ya existe un producto con ese nombre")

    producto = Producto(nombre=nombre, precio=precio, stock=stock)
    db.session.add(producto)
    db.session.commit()

    registrar_auditoria("Producto", "CREAR", f"Producto '{nombre}' creado")
    return producto


def actualizar_producto(producto: Producto, nombre: str, precio: float, stock: int) -> Producto:
    duplicado = Producto.query.filter(
        Producto.nombre == nombre,
        Producto.id != producto.id
    ).first()

    if duplicado:
        raise ValueError("Ya existe otro producto con ese nombre")

    producto.nombre = nombre
    producto.precio = precio
    producto.stock = stock
    db.session.commit()

    registrar_auditoria("Producto", "ACTUALIZAR", f"Producto ID {producto.id} actualizado")
    return producto


def eliminar_producto(producto: Producto) -> None:
    if producto.ventas:
        raise ValueError("No se puede eliminar un producto con ventas registradas")

    nombre = producto.nombre
    db.session.delete(producto)
    db.session.commit()

    registrar_auditoria("Producto", "ELIMINAR", f"Producto '{nombre}' eliminado")


def crear_cliente(nombre: str, telefono: str | None) -> Cliente:
    cliente = Cliente(nombre=nombre, telefono=telefono)
    db.session.add(cliente)
    db.session.commit()

    registrar_auditoria("Cliente", "CREAR", f"Cliente '{nombre}' creado")
    return cliente


def actualizar_cliente(cliente: Cliente, nombre: str, telefono: str | None) -> Cliente:
    cliente.nombre = nombre
    cliente.telefono = telefono
    db.session.commit()

    registrar_auditoria("Cliente", "ACTUALIZAR", f"Cliente ID {cliente.id} actualizado")
    return cliente


def eliminar_cliente(cliente: Cliente) -> None:
    if cliente.ventas:
        raise ValueError("No se puede eliminar un cliente con ventas registradas")

    nombre = cliente.nombre
    db.session.delete(cliente)
    db.session.commit()

    registrar_auditoria("Cliente", "ELIMINAR", f"Cliente '{nombre}' eliminado")


def registrar_venta(producto_id: int, cliente_id: int, cantidad: int) -> Venta:
    producto = Producto.query.get(producto_id)
    cliente = Cliente.query.get(cliente_id)

    if not producto:
        raise ValueError("Producto no encontrado")

    if not cliente:
        raise ValueError("Cliente no encontrado")

    if cantidad <= 0:
        raise ValueError("Cantidad inválida")

    if producto.stock < cantidad:
        raise ValueError("Stock insuficiente")

    total = producto.precio * cantidad
    producto.stock -= cantidad

    venta = Venta(
        producto_id=producto_id,
        cliente_id=cliente_id,
        cantidad=cantidad,
        total=total,
    )

    db.session.add(venta)
    db.session.commit()

    registrar_auditoria(
        "Venta",
        "CREAR",
        f"Venta ID {venta.id} | Producto {producto.nombre} | Cliente {cliente.nombre} | Cantidad {cantidad}",
    )

    return venta

## Condiciones de configuración del software cubiertas