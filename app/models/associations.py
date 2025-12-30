from extensions import db

# Association between Users and Roles
user_roles = db.Table(
    "user_roles",
    db.Column("user_id", db.Integer, db.ForeignKey("tbl_users.id"), primary_key=True),
    db.Column("role_id", db.Integer, db.ForeignKey("tbl_roles.id"), primary_key=True),
)

# Association between Roles and Permissions
# This must be wrapped in db.Table() and assigned to 'role_permissions'
role_permissions = db.Table(
    "role_permissions",
    db.Column("role_id", db.Integer, db.ForeignKey("tbl_roles.id"), primary_key=True),
    db.Column("permission_id", db.Integer, db.ForeignKey("tbl_permissions.id"), primary_key=True),
)