from app import db

class Musica(db.Model):
    id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    nome_musica = db.Column(db.String(255), nullable = False)
    artista = db.Column(db.String(255), nullable = False)
    genero = db.Column('genero_musica', db.String(255), nullable = False)

    def __repr__(self):
        return '<Name %r>' %self.name


class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome = db.Column(db.String(255), nullable=False)
    login = db.Column(db.String(255), nullable=False)
    senha = db.Column(db.String(255), nullable=False)

    def __repr__(self):
        return '<Name %r>' % self.name

