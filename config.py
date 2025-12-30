import os

class Config:
    # Use 4 spaces (or one Tab) for everything inside the class
    SECRET_KEY = 'chiikawa-power-12345'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///users.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False