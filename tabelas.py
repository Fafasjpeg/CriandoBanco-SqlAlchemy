from database import db

class Cliente(db.Model):
    
    __tablename__= 'clientes'
    
    id_cliente = db.Column(db.Integer, primary_key=True)
    nome_cliente = db.Column(db.String(255), nullable=False)
    senha = db.Column(db.String(255), nullable = False)
    email = db.Column(db.String(255), nullable=False, unique=True)
    telefone = db.Column(db.Integer, nullable = False, unique=True)
    
    pedidos = db.relationship('Pedido', back_populates = 'cliente')
    
    def __repr__(self):
        return f'Cliente: {self.nome_cliente} - Email: {self.email} - Telefone: {self.telefone}'
    
class Fornecedor(db.Model):
    __tablename__ = 'fornecedores'
    
    id_fornecedor = db.Column(db.Integer, primary_key = True)
    nome_fornecedor = db.Column(db.String(255), nullable=False)
    cnpj = db.Column(db.Integer, nullable = False, unique = True)
    
    # relacionamento com produtos
    produtos = db.relationship('Produto', back_populates = 'fornecedor')
    
    def __repr__(self):
        return f'Fornecedor: {self.nome_fornecedor} - CNPJ: {self.cnpj}'
    
class Produto(db.Model):
    __tablename__ = 'produtos'
    
    id_produto = db.Column(db.Integer, primary_key = True)
    nome_produto = db.Column(db.String(255), nullable = False)
    preco = db.Column(db.Float, nullable = False)
    id_fornecedor = db.Column(db.Integer, db.ForeignKey('fornecedores.id_fornecedor'), nullable=False) #chave estrangeira
    
    #relacionamentos
    fornecedor = db.relationship('Fornecedor', back_populates='produtos')
    pedidos = db.relationship('Pedido', back_populates = 'produto')
    
    def __repr__(self):
        return f'Produto: {self.nome_produto} - Preço: {self.preco} - Fornecedor: {self.id_fornecedor}'
    
class Pedido(db.Model):
    __tablename__ = 'pedidos'
    
    id_pedido = db.Column(db.Integer, primary_key = True)
    #foreign keys
    id_cliente =  db.Column(db.Integer, db.ForeignKey('clientes.id_cliente'), nullable = False)
    id_produto = db.Column(db.Integer, db.ForeignKey('produtos.id_produto'), nullable=False)
    
    descricao = db.Column(db.String(255), nullable = False)
    quantidade = db.Column(db.Integer, nullable = False)
    
    #relacionamentos
    cliente = db.relationship('Cliente', back_populates = 'pedidos')
    produto = db.relationship('Produto', back_populates = 'pedidos')
    
    def __repr__(self):
        return f'Pedido: {self.descricao} - Quantidade: {self.quantidade} - Id Cliente: {self.id_cliente} - Id Produto: {self.id_produto}'