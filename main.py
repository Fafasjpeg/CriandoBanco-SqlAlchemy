from flask import Flask, jsonify, url_for, redirect, render_template, request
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
        {'id_produto': prod.id_produto, 'nome': prod.nome_produto, 'preco': prod.preco, 'id_fornecedor': prod.id_fornecedor}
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
        {'id_pedido': ped.id_pedido, 'id_cliente': ped.id_cliente, 'id_produto': ped.id_produto, 'descricao': ped.descricao, 'quantidade': ped.quantidade} 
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

@app.route('/registrarCliente', methods = ['GET', 'POST'])
def registrar_cliente():
    
    if request.method == 'POST':
        nome_cliente = request.form['nome_cliente']
        senha = request.form['senha']
        email = request.form['email']
        telefone = request.form['telefone']
        
        with app.app_context():
            novo_cliente = Cliente(nome_cliente=nome_cliente, senha=senha, email=email, telefone=telefone)
            db.session.add(novo_cliente)
            db.session.commit()
            print("Cliente adicionado:", novo_cliente)
        
        return redirect(url_for('home'))
    
    return render_template("registrar_cliente.html")
        

@app.route('/registrarFornecedor', methods = ['GET', 'POST'])
def registrar_fornecedor():
    
    if request.method =='POST':
        nome_fornecedor=request.form['nome_fornecedor']
        cnpj = request.form['cnpj']
        
        with app.app_context():
            novo_fornecedor = Fornecedor(nome_fornecedor = nome_fornecedor, cnpj = cnpj)
            db.session.add(novo_fornecedor)
            db.session.commit()
            print("Fornecedor adicionado:", novo_fornecedor)
        
        return redirect(url_for('home'))
    
    return render_template("registrar_fornecedor.html")

@app.route('/registrarPedido', methods=['GET', 'POST'])
def registrar_pedido():
    if request.method == 'POST':
        descricao = request.form['descricao']
        nome_cliente = request.form['nome_cliente']
        nome_produto = request.form['nome_produto']
        quantidade = request.form['quantidade']

        #acha o cliente
        cliente = Cliente.query.filter_by(nome_cliente=nome_cliente).first()
        if not cliente:
            message = f"Cliente '{nome_cliente}' não encontrado."
            return render_template("registrar_pedido.html", messagecliente=message)

        id_cliente = cliente.id_cliente

        #acha o produto
        produto = Produto.query.filter_by(nome_produto=nome_produto).first()
        if not produto:
            message = f"Produto '{nome_produto}' não encontrado."
            return render_template("registrar_pedido.html", messageproduto=message)

        id_produto = produto.id_produto

        novo_pedido = Pedido(
            id_cliente=id_cliente,
            id_produto=id_produto,
            descricao=descricao,
            quantidade=quantidade
        )
        db.session.add(novo_pedido)
        db.session.commit()
        print("Pedido adicionado:", novo_pedido)
        return redirect(url_for('home'))

    return render_template("registrar_pedido.html")

@app.route('/registrarProduto', methods = ['GET', 'POST'])
def registrar_produto():
    
    if request.method == 'POST':
        nome_produto = request.form['nome_produto']
        preco= request.form['preco']
        nome_fornecedor = request.form['nome_fornecedor']
        
        fornecedor = Fornecedor.query.filter_by(nome_fornecedor=nome_fornecedor).first()
        if not fornecedor:
            message = f'Fornecedor "{nome_fornecedor}" não foi encontrado na nossa base de dados.'
            return render_template('registrar_produto.html', messagefornecedor=message)
        
        id_fornecedor = fornecedor.id_fornecedor
        
        novo_produto = Produto(
            nome_produto=nome_produto,
            preco=preco,
            id_fornecedor=id_fornecedor
        )
        db.session.add(novo_produto)
        db.session.commit()
        print("Produto adicionado:", novo_produto)
        return redirect(url_for('home'))
        
    return render_template("registrar_produto.html")

if __name__ == "__main__":
    # inserir.py
    app.run(debug=True)
    
    
    