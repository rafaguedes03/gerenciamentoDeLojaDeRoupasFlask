from flask import Blueprint, render_template, redirect, request
from flask_login import login_user, logout_user
from .models import User
from . import db, login_manager

auth = Blueprint('auth', __name__)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@auth.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(
            username=request.form['username'],
            password=request.form['password']
        ).first()
        if user:
            login_user(user)
            return redirect('/home')
    return render_template('login.html')

@auth.route('/logout')
def logout():
    logout_user()
    return redirect('/')