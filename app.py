from flask import Flask, render_template, redirect, url_for, flash, request
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secretkey'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///zero_waste.db'
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'



class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False)  
    foods = db.relationship('Food', backref='donor', lazy=True)
    requests = db.relationship('Request', backref='receiver', lazy=True)


class Food(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    location = db.Column(db.String(200), nullable=False)  
    donor_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    status = db.Column(db.String(20), default="Available") 



class Request(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    receiver_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    food_id = db.Column(db.Integer, db.ForeignKey('food.id'), nullable=False)

   
    food = db.relationship('Food', backref='requests', lazy=True)



@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


@app.route('/')
def home():
    foods = Food.query.all()
    return render_template('home.html', foods=foods)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        role = request.form['role']

        
        if User.query.filter_by(email=email).first():
            flash("Email already registered! Please login.", "warning")
            return redirect(url_for('login'))

        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        user = User(name=name, email=email, password=hashed_password, role=role)
        db.session.add(user)
        db.session.commit()
        flash("Account created successfully! Please login.", "success")
        return redirect(url_for('login'))

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(email=request.form['email']).first()
        if user and bcrypt.check_password_hash(user.password, request.form['password']):
            login_user(user)
            flash("Login successful!", "success")
            return redirect(url_for('home'))
        flash("Invalid credentials", "danger")
    return render_template('login.html')


@app.route('/logout')
def logout():
    logout_user()
    flash("Logged out successfully", "info")
    return redirect(url_for('home'))


@app.route('/add_food', methods=['GET', 'POST'])
@login_required
def add_food():
    if current_user.role != "donor":
        flash("Only donors can add food!", "danger")
        return redirect(url_for('home'))

    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        location = request.form['location']  
        food = Food(title=title, description=description, location=location, donor_id=current_user.id)
        db.session.add(food)
        db.session.commit()
        flash("Food added successfully!", "success")
        return redirect(url_for('home'))
    return render_template('add_food.html')



@app.route('/request_food/<int:food_id>', methods=['POST'])
@login_required
def request_food(food_id):
    if current_user.role != "receiver":
        flash("Only receivers can request food!", "danger")
        return redirect(url_for('home'))

    food = Food.query.get_or_404(food_id)
    if food.status != "Available":
        flash("This food is not available anymore.", "warning")
        return redirect(url_for('home'))

    food.status = "Requested"
    db.session.add(Request(receiver_id=current_user.id, food_id=food.id))
    db.session.commit()
    flash("Food requested successfully!", "success")
    return redirect(url_for('home'))


@app.route('/complete_food/<int:food_id>', methods=['POST'])
@login_required
def complete_food(food_id):
    food = Food.query.get_or_404(food_id)
    if current_user.id != food.donor_id:
        flash("Not allowed!", "danger")
        return redirect(url_for('home'))

    food.status = "Completed"
    db.session.commit()
    flash("Food marked as completed!", "success")
    return redirect(url_for('home'))

@app.route('/my_food_requests')
@login_required
def my_food_requests():
    if current_user.role != "donor":
        flash("Only donors can view requests!", "danger")
        return redirect(url_for('home'))

    requests = Request.query.join(Food).filter(Food.donor_id == current_user.id).all()
    return render_template('my_requests.html', requests=requests)



if __name__ == '__main__':
    if not os.path.exists("zero_waste.db"):
        with app.app_context():
            db.create_all()
    app.run(debug=True)
