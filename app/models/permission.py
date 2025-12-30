from datetime import datetime
from extensions import db

class PermissionTable(db.Model):
    __tablename__ = "tbl_permissions"

    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(50), unique=True, nullable=False) # e.g., 'user.view'
    name = db.Column(db.String(100), nullable=False)            # e.g., 'View Users'
    module = db.Column(db.String(50), nullable=False)          # e.g., 'Users'
    description = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Permission {self.code}>"