# 2P_SQLAlchemy

# Criar um ambiente virtual
Codespace -> python -m venv nome_ambiente_virtual
VS Code -> py -m venv nome_ambiente_virtual

# Ativar o ambiente virtual
Codespace -> . nome_ambiente_virtual/bin/activate
VS Code -> nome_ambiente_virtual/Scripts/activate

# Instalador de módulo no Python -> pip
pip install sqlalchemy alembic
# SQL ALCHEMY -> ORM
# ALEMBIC -> Migrar os dados para a base de dados

# Criar ficheiro com listagem dos módulos do projeto
pip freeze > requirements.txt

# Instalar os módulos a partir do requirements.txt
pip install -r requirements.txt

# Ativar chaves estrangeiras no sqlite
@event.listens_for(db,"connect")
def enable_foreign_keys(dbapi_connection,connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

# Inicializar o alembic
alembic init alembic
    # Cria a pasta alembic
    # Cria o ficheiro alembic.ini

# Configurar o alembic.ini com a base de dados que vai ficar associada
sqlalchemy.url = sqlite:///tasks.db
# Configurar env.py
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..")))

from models import Base
target_metadata = Base.metadata

# Criar o ficheiro de configuração
alembic revision --autogenerate -m "Create tables"
# Migrar para a base de dados
alembic upgrade head
