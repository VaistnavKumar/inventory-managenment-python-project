from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///inventory.db'
app.config['SECRET_KEY'] = 'inv_secret'

db = SQLAlchemy(app)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    category = db.Column(db.String(50))
    quantity = db.Column(db.Integer)
    price = db.Column(db.Float)

@app.before_first_request
def create_tables():
    db.create_all()

@app.route('/')
def index():
    products = Product.query.all()
    return render_template('index.html', products=products)

@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    category = request.form['category']
    quantity = int(request.form['quantity'])
    price = float(request.form['price'])
    db.session.add(Product(name=name, category=category, quantity=quantity, price=price))
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete(id):
    p = Product.query.get_or_404(id)
    db.session.delete(p)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/api/products')
def api_products():
    products = Product.query.all()
    return jsonify([{ 'id': p.id, 'name': p.name, 'category': p.category, 'quantity': p.quantity, 'price': p.price } for p in products])

if __name__ == '__main__':
    app.run(port=6001, debug=True)
