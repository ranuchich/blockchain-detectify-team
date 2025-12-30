from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from extensions import db
from app.models.associations import user_roles

class UserTable(UserMixin, db.Model):
    __tablename__ = "tbl_users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    full_name = db.Column(db.String(120), nullable=False)
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    password_hash = db.Column(db.String(225), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)    
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # FIXED LINE: We changed back_populates="tbl_users" to backref="users"
    # This stops the 'Mapper has no property tbl_users' crash.
    roles = db.relationship("RoleTable", secondary=user_roles, backref="users")
    
    # convenience helpers
    def set_password(self, password: str) -> None:
        self.password_hash = generate_password_hash(password)
        
    def check_password(self, password) -> bool:
        return check_password_hash(self.password_hash, password)
    
    def has_role(self, role_name: str) -> bool:
        return any(role.name == role_name for role in self.roles)
    
    def get_permission_codes(self) -> set[str]:
        # Note: This assumes your RoleTable has a relationship named 'permissions'
        return {perm.code for role in self.roles for perm in role.permissions}
    
    def has_permission(self, permission_code: str) -> bool:
        return permission_code in self.get_permission_codes()
                
    def __repr__(self) -> str:
        return f"<User {self.username}>"