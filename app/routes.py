from flask import Blueprint, render_template, request, redirect
from flask_login import login_required
from .models import Cliente, Produto, Venda
from . import db

main = Blueprint('main', __name__)

@main.route('/home')
@login_required
def home():
    return render_template('home.html')

# CLIENTES
@main.route('/clientes')
@login_required
def clientes():
    busca = request.args.get('busca')
    clientes = Cliente.query.filter(Cliente.nome.contains(busca)).all() if busca else Cliente.query.all()
    return render_template('clientes.html', clientes=clientes)

@main.route('/cliente/novo', methods=['GET', 'POST'])
@login_required
def novo_cliente():
    if request.method == 'POST':
        db.session.add(Cliente(nome=request.form['nome']))
        db.session.commit()
        return redirect('/clientes')
    return render_template('cliente_form.html')

@main.route('/cliente/excluir/<int:id>')
@login_required
def excluir_cliente(id):
    Cliente.query.filter_by(id=id).delete()
    db.session.commit()
    return redirect('/clientes')

# PRODUTOS
@main.route('/produtos')
@login_required
def produtos():
    busca = request.args.get('busca')
    produtos = Produto.query.filter(Produto.nome.contains(busca)).all() if busca else Produto.query.all()
    return render_template('produtos.html', produtos=produtos)

@main.route('/produto/novo', methods=['GET', 'POST'])
@login_required
def novo_produto():
    if request.method == 'POST':
        db.session.add(Produto(
            nome=request.form['nome'],
            quantidade=request.form['quantidade'],
            valor_unitario=request.form['valor']
        ))
        db.session.commit()
        return redirect('/produtos')
    return render_template('produto_form.html')

# VENDAS
@main.route('/vendas')
@login_required
def vendas():
    vendas = Venda.query.all()
    return render_template('vendas.html', vendas=vendas)

@main.route('/venda/nova', methods=['GET', 'POST'])
@login_required
def nova_venda():
    if request.method == 'POST':
        db.session.add(Venda(
            cliente_nome=request.form['cliente'],
            valor_total=request.form['valor']
        ))
        db.session.commit()
        return redirect('/vendas')
    return render_template('venda_form.html')
