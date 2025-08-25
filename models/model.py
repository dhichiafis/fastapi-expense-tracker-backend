from sqlalchemy.orm import relationship
from sqlalchemy import Column,String,Integer,ForeignKey,Float


from database import Base


class User(Base):
    __tablename__='users'
    id=Column('id',Integer,primary_key=True)
    username=Column('username',String,unique=True)
    password=Column('password',String)
    account=relationship('Account',back_populates='user',uselist=False)
    transactions=relationship('Transaction',back_populates='user')
    
class Account(Base):
    __tablename__='accounts'
    id=Column('id',Integer,primary_key=True)
    balance=Column('balance',Float)
    user_id=Column('user_id',Integer,ForeignKey('users.id'))
    user=relationship('User',back_populates='account')
    transactions=relationship('Transaction',back_populates='account')
    
class Transaction(Base):
    __tablename__='transactions'
    id=Column('id',Integer,primary_key=True)
    account_id=Column('account_id',Integer,ForeignKey('accounts.id'))
    user_id=Column('user_id',Integer,ForeignKey('users.id'))
    amount=Column('amount',Float)
    description=Column('description',String)
    type=Column('type',String)
    user=relationship('User',back_populates='transactions')
    account=relationship('Account',back_populates='transactions')
    
