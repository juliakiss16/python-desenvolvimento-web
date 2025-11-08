
#1 - Importar
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# "Banco de Dados" - Lista (Persistencia)
lista_tarefas = [
    "Aprender HTML",
    "Lutar MMA",
    "Fazer o almoco"
]

# Rotas - senai.com/aluno #index=home
#Rota Padrao
#GET - listar , POST - cadastrar
@app.route("/", methods =['GET', 'POST'])
def index():

    #Se ele quer cadastrar:
    if request.method == 'POST':
        nova_tarefa = request.form['tarefa']

    #Adiciono a nova tarefa na lista
        lista_tarefas.append(nova_tarefa)

    #Redireciono para o index (recarrega a pagina)
        return redirect(url_for('index'))

    return render_template("index.html", tarefas=lista_tarefas)

if __name__ == "__main__":
    app.run(debug=True)

