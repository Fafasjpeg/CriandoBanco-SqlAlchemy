from main import app, db
from tabelas import Cliente, Fornecedor, Produto, Pedido

with app.app_context():
    # db.drop_all()   # apaga todas as tabelas
    
    for novo in db.session:
        print("Linha Adicionada:", novo)
    
    db.session.commit()
    

