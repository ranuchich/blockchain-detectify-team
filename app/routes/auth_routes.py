from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app.models.user import UserTable
from extensions import db

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get("username")
        password = request.form.get("password")
        
        # 1. SEARCH for the user (don't add them!)
        user = UserTable.query.filter_by(username=username).first()
        
        # 2. CHECK if they exist and password matches
        if user and user.check_password(password):
            login_user(user) # <--- This tells Flask "Remember this guy"
            flash("Logged in!", "success")
            return redirect(url_for("users.index"))
        else:
            flash("Wrong info!", "danger")
    return render_template('auth/login.html')

# NEW: Added the missing register route to stop the BuildError
@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('users.index'))
        
    if request.method == 'POST':
        # Your registration logic goes here (getting form data, creating UserTable)
        # For now, we just redirect to stop the crash
        flash("Registration is not yet implemented.", "info")
        return redirect(url_for('auth.login'))
        
    return render_template('auth/register.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("auth.login"))