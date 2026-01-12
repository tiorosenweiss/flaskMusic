from flask import Flask, render_template, request, redirect, session, flash, url_for, make_response

from flask_sqlalchemy import SQLAlchemy

from flask_wtf.csrf import CSRFProtect

app = Flask(__name__)

app.config.from_pyfile('config.py')


db = SQLAlchemy(app)

csrf = CSRFProtect(app)

from views_musica import *
from views_usuario import *

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)