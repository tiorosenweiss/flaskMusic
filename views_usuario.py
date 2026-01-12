from flask import render_template, request, redirect, session, flash, url_for, make_response
from definicoes import FormularioUsuario, FormularioCadastroUsuario
from app import  app, db
from definicoes import  FormularioUsuario
from models import Usuario
from flask_bcrypt import generate_password_hash, check_password_hash


@app.route('/login', methods=['GET', 'POST'])
def login():
    from models import Usuario

    form = FormularioUsuario(request.form)

    if request.method == 'POST':
        usuario_input = form.usuario.data
        senha_input = form.senha.data

        usuario = Usuario.query.filter_by(login=usuario_input).first()

        senha = check_password_hash(usuario.senha, senha_input)

        if usuario and senha:
                session['usuario_logado'] = usuario.login
                flash(f"Usuario {usuario.login} logado com sucesso!")
                return redirect(url_for('listarMusicas'))

        flash("Usuário ou Senha Incorreta!")
        return redirect(url_for('login'))

    # Se for GET, renderiza a página de login
    return render_template('login.html', form = form)
@app.route('/cadastraUsuario')
def cadastrar_usuario():

    if 'usuario_logado' not in session or session['usuario_logado'] == None:
        return redirect(url_for('login'))

    form = FormularioCadastroUsuario()
    return render_template('cadastrar_usuario.html', titulo="Cadastrar Usuário", form=form)

@app.route('/addUsuario', methods=['POST',])
def adicionar_usuario():

    formRecebido = FormularioCadastroUsuario(request.form)

    if not formRecebido.validate_on_submit():
        return redirect(url_for('cadastraUsuario'))

    nome = formRecebido.nome.data
    usuario = formRecebido.usuario.data
    senha = generate_password_hash(formRecebido.senha.data).decode('utf-8')

    usuario_existe = Usuario.query.filter_by(login=usuario).first()

    if usuario_existe:
        flash('Usuário já cadastrado!')
        return redirect(url_for('cadastraUsuario'))

    novo_usuario = Usuario(nome = nome,login = usuario, senha = senha)

    db.session.add(novo_usuario)
    db.session.commit()

    flash(f"Usuaário {novo_usuario.nome} cadastrado com sucesso!")

    return redirect((url_for('listarMusicas')))





@app.route('/sair')
def sair():
    # 1. Limpa os dados da sessão no lado do servidor
    session.clear()

    # 2. Cria uma resposta de redirecionamento
    response = make_response(redirect(url_for('login')))

    # 3. Força a expiração do cookie de sessão no navegador
    # O valor 'session' é o nome padrão do cookie do Flask
    response.set_cookie('session', '', expires=0)

    flash("Sessão encerrada com total segurança!")
    return response