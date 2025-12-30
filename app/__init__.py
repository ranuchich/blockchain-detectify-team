# app/__init__.py
from flask import Flask, redirect, url_for, jsonify
from config import Config
from extensions import db, csrf, login_manager
from app.models.user import UserTable

def create_app(config_class: type[Config] = Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    csrf.init_app(app)
    login_manager.init_app(app)

    # Optional settings
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Please log in to access this page."
    login_manager.login_message_category = "warning"

    @login_manager.user_loader
    def load_user(user_id):
        return UserTable.query.get(int(user_id))

    # --- Register Blueprints ---
    from app.routes.user_routes import user_bp
    from app.routes.role_routes import role_bp
    from app.routes.permissions_routes import permission_bp
    from app.routes.auth_routes import auth_bp

    app.register_blueprint(user_bp)
    app.register_blueprint(role_bp)
    app.register_blueprint(permission_bp)
    app.register_blueprint(auth_bp)

    # --- Main Routes ---
    @app.route("/")
    def home():
        return redirect(url_for("users.index"))

    # --- DIAGNOSTIC ROUTE: Run this to see why you are redirected ---
    @app.route("/whoami")
    def whoami():
        from flask_login import current_user
        if not current_user.is_authenticated:
            return "Server says: YOU ARE NOT LOGGED IN. Check your config.py for a SECRET_KEY!"
        
        return jsonify({
            "username": current_user.username,
            "roles": [role.name for role in current_user.roles],
            "is_active": current_user.is_active
        })

    # --- ADMIN SETUP ROUTE: Run this once to fix your account ---
    @app.route("/admin-setup")
    def admin_setup():
        from app.models.role import RoleTable
        # 1. Ensure Admin role exists
        admin_role = RoleTable.query.filter_by(name='Admin').first()
        if not admin_role:
            admin_role = RoleTable(name='Admin', description='Full System Access')
            db.session.add(admin_role)
            db.session.commit()

        # 2. Get the logged in user and make them Admin
        from flask_login import current_user
        if current_user.is_authenticated:
            if admin_role not in current_user.roles:
                current_user.roles.append(admin_role)
                db.session.commit()
                return f"Success! {current_user.username} is now an Admin. RESTART YOUR BROWSER and try again."
            return "You are already an Admin."
        return "Error: You must be logged in first to use this setup route!"

    # --- Database Initialization ---
    with app.app_context():
        from app.models.user import UserTable
        from app.models.role import RoleTable
        from app.models.permission import PermissionTable
        db.create_all()
        
    return app