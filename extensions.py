from flask_sqlalchemy import SQLAlchemy
from flask_wtf import CSRFProtect
from flask_login import LoginManager  # ADD THIS

db = SQLAlchemy()
csrf = CSRFProtect()
login_manager = LoginManager()  # ADD THIS
login_manager.login_view = "auth.login"  # optional default login route
login_manager.login_message = "Please log in to access this page."
login_manager.login_message_category = "warning"
