from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def init_db(app):

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///greenleaf.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    with app.app_context():
        from models import User, Product, Supplier, Sale, SaleItem

        db.create_all()

    print("GreenLeaf Grocers Database Connected Successfully!")
