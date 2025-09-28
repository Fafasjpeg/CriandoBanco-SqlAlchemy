from flask import Flask, jsonify, url_for, redirect, render_template
from database import db
from tabelas import Cliente, Fornecedor, Produto, Pedido

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///meubanquinho.db' # config do banco
db.init_app(app) # inicia o db no app

@app.route('/')
def index():
    return redirect(url_for('home'))

@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/listarprodutos')
def listar_produtos():
    produtos = Produto.query.all()
    lista = [
        {'id_produto': prod.id_produto, 'nome': prod.nome_produto, 'preço': prod.preco, 'id_fornecedor': prod.id_fornecedor}
        for prod in produtos
    ]
    return jsonify(lista)

@app.route("/listarclientes")
def listar_clientes():
    clientes = Cliente.query.all()
    lista = [
        {"id_cliente": c.id_cliente, "nome_cliente": c.nome_cliente, "email": c.email, "telefone": c.telefone}
        for c in clientes
    ]
    return jsonify(lista)

@app.route('/listarpedidos')
def listar_pedidos():
    pedidos = Pedido.query.all()
    lista = [
        {'id_pedido': ped.id_pedido, 'id_cliente': ped.id_cliente, 'id_produto': ped.id_produto, 'descrição': ped.descricao, 'quantidade': ped.quantidade} 
        for ped in pedidos
        ]
    return jsonify(lista)

@app.route('/listarfornecedores')
def listar_fornecedores():
    fornecedores = Fornecedor.query.all()
    lista= [
        {'id_fornecedor':forn.id_fornecedor, 'nome_fornecedor': forn.nome_fornecedor, 'cnpj': forn.cnpj}
        for forn in fornecedores
    ]
    return jsonify(lista)

if __name__ == "__main__":
    # inserir.py
    app.run(debug=True)
    
    
    