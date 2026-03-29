from flask import (
    Blueprint,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    url_for,
)

from app.config import settings
from app.db import db
from app.models import AuditLog, Cliente, Producto, Venta
from app.services import (
    actualizar_cliente,
    actualizar_producto,
    crear_cliente,
    crear_producto,
    eliminar_cliente,
    eliminar_producto,
    registrar_venta,
)
from app.validators import (
    validar_cantidad,
    validar_precio,
    validar_stock,
    validar_texto_requerido,
)

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    total_productos = Producto.query.count()
    total_clientes = Cliente.query.count()
    total_ventas = Venta.query.count()
    total_ingresos = db.session.query(db.func.coalesce(db.func.sum(Venta.total), 0)).scalar()

    ultimas_ventas = Venta.query.order_by(Venta.fecha.desc()).limit(5).all()

    return render_template(
        "index.html",
        version=settings.APP_VERSION,
        total_productos=total_productos,
        total_clientes=total_clientes,
        total_ventas=total_ventas,
        total_ingresos=total_ingresos,
        ultimas_ventas=ultimas_ventas,
    )


@main_bp.route("/health")
def health():
    return jsonify(
        {
            "status": "ok",
            "app": "muebles_mvp",
            "version": settings.APP_VERSION,
            "env": settings.APP_ENV,
        }
    )


@main_bp.route("/productos", methods=["GET", "POST"])
def productos():
    if request.method == "POST":
        try:
            nombre = validar_texto_requerido(request.form.get("nombre"), "nombre")
            precio = validar_precio(request.form.get("precio", ""))
            stock = validar_stock(request.form.get("stock", ""))

            crear_producto(nombre, precio, stock)
            flash("Producto creado correctamente", "success")
            return redirect(url_for("main.productos"))
        except Exception as e:
            flash(str(e), "danger")

    productos = Producto.query.order_by(Producto.id.desc()).all()
    return render_template("productos.html", productos=productos)


@main_bp.route("/productos/<int:producto_id>/editar", methods=["GET", "POST"])
def editar_producto(producto_id: int):
    producto = Producto.query.get_or_404(producto_id)

    if request.method == "POST":
        try:
            nombre = validar_texto_requerido(request.form.get("nombre"), "nombre")
            precio = validar_precio(request.form.get("precio", ""))
            stock = validar_stock(request.form.get("stock", ""))

            actualizar_producto(producto, nombre, precio, stock)
            flash("Producto actualizado correctamente", "success")
            return redirect(url_for("main.productos"))
        except Exception as e:
            flash(str(e), "danger")

    return render_template("producto_form.html", producto=producto)


@main_bp.route("/productos/<int:producto_id>/eliminar", methods=["POST"])
def borrar_producto(producto_id: int):
    producto = Producto.query.get_or_404(producto_id)

    try:
        eliminar_producto(producto)
        flash("Producto eliminado correctamente", "success")
    except Exception as e:
        flash(str(e), "danger")

    return redirect(url_for("main.productos"))


@main_bp.route("/clientes", methods=["GET", "POST"])
def clientes():
    if request.method == "POST":
        try:
            nombre = validar_texto_requerido(request.form.get("nombre"), "nombre")
            telefono = (request.form.get("telefono") or "").strip() or None

            crear_cliente(nombre, telefono)
            flash("Cliente creado correctamente", "success")
            return redirect(url_for("main.clientes"))
        except Exception as e:
            flash(str(e), "danger")

    clientes = Cliente.query.order_by(Cliente.id.desc()).all()
    return render_template("clientes.html", clientes=clientes)


@main_bp.route("/clientes/<int:cliente_id>/editar", methods=["GET", "POST"])
def editar_cliente(cliente_id: int):
    cliente = Cliente.query.get_or_404(cliente_id)

    if request.method == "POST":
        try:
            nombre = validar_texto_requerido(request.form.get("nombre"), "nombre")
            telefono = (request.form.get("telefono") or "").strip() or None

            actualizar_cliente(cliente, nombre, telefono)
            flash("Cliente actualizado correctamente", "success")
            return redirect(url_for("main.clientes"))
        except Exception as e:
            flash(str(e), "danger")

    return render_template("cliente_form.html", cliente=cliente)


@main_bp.route("/clientes/<int:cliente_id>/eliminar", methods=["POST"])
def borrar_cliente(cliente_id: int):
    cliente = Cliente.query.get_or_404(cliente_id)

    try:
        eliminar_cliente(cliente)
        flash("Cliente eliminado correctamente", "success")
    except Exception as e:
        flash(str(e), "danger")

    return redirect(url_for("main.clientes"))


@main_bp.route("/ventas", methods=["GET", "POST"])
def ventas():
    if request.method == "POST":
        try:
            producto_id = int(request.form.get("producto_id", "0"))
            cliente_id = int(request.form.get("cliente_id", "0"))
            cantidad = validar_cantidad(request.form.get("cantidad", ""))

            registrar_venta(producto_id, cliente_id, cantidad)
            flash("Venta registrada correctamente", "success")
            return redirect(url_for("main.ventas"))
        except Exception as e:
            flash(str(e), "danger")

    ventas = Venta.query.order_by(Venta.fecha.desc()).all()
    productos = Producto.query.order_by(Producto.nombre.asc()).all()
    clientes = Cliente.query.order_by(Cliente.nombre.asc()).all()

    return render_template(
        "ventas.html",
        ventas=ventas,
        productos=productos,
        clientes=clientes,
    )


@main_bp.route("/auditoria")
def auditoria():
    logs = AuditLog.query.order_by(AuditLog.fecha.desc()).limit(50).all()
    return render_template("auditoria.html", logs=logs)