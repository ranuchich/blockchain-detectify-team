from datetime import datetime
from extensions import db
# IMPORT role_permissions ONLY FROM associations
from app.models.associations import role_permissions 

class RoleTable(db.Model):
    __tablename__ = "tbl_roles"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    description = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Use the STRING "PermissionTable" here instead of importing the class
    permissions = db.relationship(
        "PermissionTable", 
        secondary=role_permissions, 
        backref="roles"
    )

    def __repr__(self):
        return f"<Role {self.name}>"