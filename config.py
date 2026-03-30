class Config:
    SECRET_KEY = "your_secret_key_here"
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:root@localhost/library"
    SQLALCHEMY_TRACK_MODIFICATIONS = False