from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from models import Pessoa, Tokens
from datetime import datetime
from dotenv import load_dotenv
from secrets import token_hex
import os

load_dotenv() 


DATABASE_URL = os.getenv("DATABASE_URL")

app = FastAPI()

def conectar_banco():
    engine = create_engine(DATABASE_URL, echo=True)
    Session = sessionmaker(bind=engine)
    return Session()


@app.post('/cadastro')
def cadastro(nome: str, email: str, senha: str):
    session = conectar_banco()
    usuario = session.query(Pessoa).filter_by(email=email).all()
    if len(usuario) == 0:
        x = Pessoa(nome=nome, email=email, senha=senha)
        session.add(x)
        session.commit()
        return {'status': f'usuario:{nome} cadastrado com sucesso!'}
    elif len(usuario) > 0:
        return {'status': 'Usuário já cadastrado.'}
    


@app.post('/login')
def login(email: str, senha: str):
    session = conectar_banco()
    usuario = session.query(Pessoa).filter_by(email=email, senha=senha).all()
    if len(usuario) == 0:
        return {'status': 'Usuário inexistente!'}
    
    while True:
        token = token_hex(50)
        token_existe = session.query(Tokens).filter_by(token=token).all()
        if len(token_existe) == 0:
            pessoa_existe = session.query(Tokens).filter_by(id_pessoa=usuario[0].id).all()
            if len(pessoa_existe) == 0:
                novo_token = Tokens(id_pessoa=usuario[0].id, token=token)
                session.add(novo_token)
            elif len(pessoa_existe) > 0:
                pessoa_existe[0].token = token
                pessoa_existe[0].data = datetime.now()
            
            session.commit()
            break
    return token