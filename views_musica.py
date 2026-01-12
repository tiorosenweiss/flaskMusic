from flask import render_template, request, redirect, session, flash, url_for, make_response, send_from_directory

from definicoes import recupera_imagem, deletar_imagem, FormularioMusica
from models import Musica
from app import db, app
from definicoes import recupera_imagem, deletar_imagem, FormularioMusica, FormularioUsuario
import time


@app.route('/')
def listarMusicas():
    if 'usuario_logado' not in session or session['usuario_logado'] is None:
        return redirect(url_for('login'))  # Redireciona para a nova rota unificada

    lista = Musica.query.order_by(Musica.id)

    return render_template('lista_musica.html', titulo='Músicas Cadastradas', musicas=lista)


@app.route('/cadastrar')
def cadastrar_musica():
    if 'usuario_logado' not in session or session['usuario_logado'] is None:
        return redirect(url_for('login'))

    form = FormularioMusica()
    return render_template('cadastra_musica.html', titulo="Cadastrar Música", form=form)




@app.route('/adicionar', methods=['POST'])
def adicionar_musica():
    if 'usuario_logado' not in session or session['usuario_logado'] is None:
        return redirect(url_for('login'))

    formRecebido = FormularioMusica(request.form)

    if not formRecebido.validate_on_submit():
        return redirect(url_for('cadastrar_musica'))

    nome = formRecebido.nome.data
    artista = formRecebido.artista.data
    genero = formRecebido.genero.data

    ''''nome = request.form['txtNomeMusica']
     artista = request.form['txtArtista']
     genero = request.form['txtGenero']'''
    # lista.append(Musica(nome, artista, genero))
    musica = Musica.query.filter_by(nome_musica=nome).first()
    if musica:
        flash("Música já está cadastrada!")
        return redirect(url_for('listarMusicas'))

    nova_musica = Musica(nome_musica=nome, artista=artista, genero=genero)

    db.session.add(nova_musica)

    db.session.commit()

    arquivo = request.files['arquivo']

    if arquivo:

        pasta_arquivos = app.config['UPLOADS_PASTA']

        nome_arquivo = arquivo.filename

        nome_arquivo = nome_arquivo.split('.')

        extensao = nome_arquivo[len(nome_arquivo) - 1]

        momento = time.time()

        nome_completo = f'album{nova_musica.id}_{momento}.{extensao}'

        arquivo.save(f'{pasta_arquivos}/{nome_completo}')

    return redirect(url_for('listarMusicas'))


@app.route('/editar/<int:id>')
def editar(id):
    if 'usuario_logado' not in session or session['usuario_logado'] is None:
        return redirect(url_for('login'))

    musicaBuscada = Musica.query.filter_by(id=id).first()

    form = FormularioMusica()

    form.nome.data = musicaBuscada.nome_musica
    form.artista.data = musicaBuscada.artista
    form.genero.data = musicaBuscada.genero

    album = recupera_imagem(id)

    return render_template('editar_musica.html',
                           titulo='Editar Música',
                           musica=form,
                           album_musica=album, id=id)


@app.route('/excluir/<int:id>')
def excluir(id):
    if 'usuario_logado' not in session or session['usuario_logado'] is None:
        return redirect(url_for('login'))

    Musica.query.filter_by(id=id).delete()

    deletar_imagem(id)

    db.session.commit()

    flash("Musica excluída com sucesso")

    return redirect(url_for('listarMusicas'))


@app.route('/atualizar', methods=['POST', ])
def atualizar():

    formRecebido = FormularioMusica(request.form)

    if formRecebido.validate_on_submit():

        musica = Musica.query.filter_by(id=request.form['txtId']).first()
        
        musica.nome_musica = formRecebido.nome.data
        musica.artista = formRecebido.artista.data
        musica.genero = formRecebido.genero.data


    flash("Música edita com sucesso!")
    return redirect(url_for('listarMusicas'))





@app.route('/uploads/<nome_imagem>')
def imagem(nome_imagem):
    return send_from_directory('uploads', nome_imagem)
