import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'clave-super-secreta-odontologica'
    
    # TEMPORAL: Usa SQLite para desarrollar
    #SQLALCHEMY_DATABASE_URI = 'sqlite:///consultorio_dental.db'
    #SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    #Para PostgreSQL
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:123456@localhost:5432/consultorio_dental'
    SQLALCHEMY_TRACK_MODIFICATIONS = False