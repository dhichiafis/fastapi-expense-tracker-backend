from sqlalchemy import create_engine

from sqlalchemy.orm import declarative_base,sessionmaker
Base=declarative_base()

db_url="sqlite:///firtyserse.db"

engine=create_engine(db_url)


SessionFactory=sessionmaker(bind=engine,autoflush=False,autocommit=False)


def connect():
    db=SessionFactory()
    
    try:
        yield db 
    finally:
        db.close()