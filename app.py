from flask import Flask, jsonify, request, render_template, abort, redirect, url_for, flash, g
from flask_login import LoginManager, login_user, current_user, logout_user, login_required
import psycopg2
import sqlite3
import json
import werkzeug
from daos.user_dao import UserDAO

def create_app():
    app = Flask(__name__)
    login_manager = LoginManager()
    login_manager.init_app(app)
    app.config.from_file("development.json", load=json.load)
    app.secret_key = app.config["SECRETKEY"]

    def get_db():
        db = g.get("_database")
        if not db:
        # will eventually switch to this once i have psql support
        #     g._database = db = psycopg2.connect(
        #     dbname = app.config["DBNAME"], user = app.config["DBUSER"],
        #     password=app.config["DBPASS"], host=app.config["DBHOST"], port=app.config["DBPORT"])
            g._database = db = sqlite3.connect("gaussle.db")
            db = g._database
        return db
    
    @login_manager.user_loader
    def user_loader(id):
        dao = UserDAO(get_db())
        user = dao.load_user(id)
        if not user:
            return
        return user

    @app.teardown_appcontext
    def cleanup(exception):
        db = g.get("_database")
        if db:
            db.close()

    @app.route("/")
    def home():
        return render_template("main.html")
    
    return app