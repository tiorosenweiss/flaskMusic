import os


servidor = 'db'

SECRET_KEY= 'AgoraDescriptografaEssaMerdaAqui1980'

SQLALCHEMY_DATABASE_URI = \
'{SGBD}://{usuario}:{senha}@{servidor}/{database}'.format(
    SGBD = 'mysql+mysqlconnector',
    usuario = 'root',
    senha = '12345',
    servidor = '192.168.56.101',
    database = 'playmusica'
)

UPLOADS_PASTA = os.path.dirname(os.path.abspath(__file__)) + '/uploads'