from main import app, db
from tabelas import Cliente, Fornecedor, Produto, Pedido

with app.app_context():
    # db.drop_all()   # apaga todas as tabelas
    db.create_all()  # cria as tabelas
    
    # ---------- CLIENTES ----------
    c1 = Cliente(nome_cliente='Fabrizio', senha='1234', email='fabri@gmail.com', telefone=11111111)
    c2 = Cliente(nome_cliente='Paty', senha='5678', email='paty@gmail.com', telefone=22222222)
    c3 = Cliente(nome_cliente='Gael', senha='abcd', email='gael@gmail.com', telefone=33333333)

    db.session.add_all([c1, c2, c3])

    # ---------- FORNECEDORES ----------
    f1 = Fornecedor(nome_fornecedor='McDonalds', cnpj=123456789)
    f2 = Fornecedor(nome_fornecedor='Atacadao', cnpj=987654321)

    db.session.add_all([f1, f2])

    # ---------- PRODUTOS ----------
    p1 = Produto(nome_produto='burguer', preco=10.0, id_fornecedor=1)
    p2 = Produto(nome_produto='batata', preco=15.5, id_fornecedor=1)
    p3 = Produto(nome_produto='papel higienico', preco=7.25, id_fornecedor=2)
    p4 = Produto(nome_produto='vassoura', preco=12.0, id_fornecedor=2)
    p5 = Produto(nome_produto='nugget', preco=20.0, id_fornecedor=1)

    db.session.add_all([p1, p2, p3, p4, p5])

    # ---------- PEDIDOS ----------
    ped1 = Pedido(id_cliente=1, id_produto=1, descricao='Pedido 1', quantidade=2)
    ped2 = Pedido(id_cliente=1, id_produto=2, descricao='Pedido 2', quantidade=1)
    ped3 = Pedido(id_cliente=2, id_produto=3, descricao='Pedido 3', quantidade=5)
    ped4 = Pedido(id_cliente=2, id_produto=4, descricao='Pedido 4', quantidade=3)
    ped5 = Pedido(id_cliente=3, id_produto=5, descricao='Pedido 5', quantidade=2)
    ped6 = Pedido(id_cliente=3, id_produto=1, descricao='Pedido 6', quantidade=4)
    ped7 = Pedido(id_cliente=1, id_produto=5, descricao='Pedido 7', quantidade=1)

    db.session.add_all([ped1, ped2, ped3, ped4, ped5, ped6, ped7]) 
    
    for novo in db.session:
        print("Linha Adicionada:", novo)
    
    db.session.commit()
    

