from flask import Flask, render_template, redirect, request, flash
import json
import ast

app = Flask(__name__)
app.config['SECRET_KEY'] = 'TEESIED3V'
logado = False

@app.route('/')
def home():
    global logado
    logado = False
    return render_template('login.html')


@app.route('/adm')
def adm():
    if logado == True:
        with open('usuarios.json', encoding='utf-8') as usuariosTemp:
                usuarios = json.load(usuariosTemp)
        return render_template('administrator.html', usuarios=usuarios)
    if logado == False:
        return redirect('/')

@app.route('/login', methods=['GET', 'POST'])
def login():

    global logado 

    name = request.form.get('name')
    password = request.form.get('password')

    if name == 'adm' and password == '4567':
        logado = True
        return redirect('/adm')

    with open('usuarios.json', encoding='utf-8') as usuariosTemp:
        usuarios = json.load(usuariosTemp)
        for usuario in usuarios:
            if usuario['nome'] == name and usuario['senha'] == password:
                return render_template('user.html')

    flash('USUARIO INVÁLIDO')
    return redirect('/')

@app.route('/registrerUser', methods=['POST'])
def registrerUser():
    global logado
    name = request.form.get('name')
    password = request.form.get('password')
    
    user = [{'nome': name, 'senha': password}]
    
    with open('usuarios.json', encoding='utf-8') as usuariosTemp:
        usuarios = json.load(usuariosTemp)

    newUser = user + usuarios

    with open('usuarios.json', 'w', encoding='utf-8') as gravarTemp:
        json.dump(newUser, gravarTemp, indent=4)
    logado = True
    flash(f'{name} REGISTERED')

    flash('User registered successfully!')
    return redirect('/adm')

@app.route('/deleteuser', methods=['POST'])
def deleteUser():
    global logado
    logado = True
    user = request.form.get('deleteduser')
    userDict = ast.literal_eval(user)
    with open('usuarios.json') as usuariosTemp:
        usuariosJson = json.load(usuariosTemp)
        for c in usuariosJson:
                if c == userDict:
                    usuariosJson.remove(c)
                    with open('usuarios.json', 'w') as usuariosExcluir:
                        json.dump(usuariosJson, usuariosExcluir, indent=4)

                
    flash(f'DELETED')

    return redirect('/adm')
if __name__ == "__main__":
    app.run(debug=True)




