import logging
import time

from flask import Flask, g, request

from app.config import settings
from app.db import db
from app.logging_config import setup_logging
from app.models import Cliente, Producto
from app.routes import main_bp


def create_app(test_config: dict | None = None):
    app = Flask(__name__)

    app.config["SECRET_KEY"] = settings.SECRET_KEY
    app.config["SQLALCHEMY_DATABASE_URI"] = settings.sqlalchemy_database_uri
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    if test_config:
        app.config.update(test_config)

    setup_logging(settings.LOG_LEVEL)

    db.init_app(app)

    with app.app_context():
        from app import models  # noqa: F401
        db.create_all()

    app.register_blueprint(main_bp)

    @app.before_request
    def before_request():
        g.start_time = time.perf_counter()

    @app.after_request
    def after_request(response):
        duration_ms = round((time.perf_counter() - g.start_time) * 1000, 2)
        logging.getLogger(__name__).info(
            "%s %s | status=%s | duration_ms=%s",
            request.method,
            request.path,
            response.status_code,
            duration_ms,
        )
        return response

    @app.cli.command("seed")
    def seed():
        if not Producto.query.first():
            db.session.add_all(
                [
                    Producto(nombre="Sofá 3 cuerpos", precio=2500, stock=5),
                    Producto(nombre="Mesa comedor 6 sillas", precio=3200, stock=3),
                    Producto(nombre="Ropero 4 puertas", precio=2800, stock=4),
                ]
            )

        if not Cliente.query.first():
            db.session.add_all(
                [
                    Cliente(nombre="Juan Pérez", telefono="70000001"),
                    Cliente(nombre="María López", telefono="70000002"),
                ]
            )

        db.session.commit()
        print("Datos semilla cargados correctamente")

    return app