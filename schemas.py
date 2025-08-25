from pydantic import BaseModel
from typing import List
from enum import Enum 


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None

class Type(str,Enum):
    INCOME='income'
    EXPENSE='expense'
    
    
class TransactionCreate(BaseModel):
    amount:float 
    description:str 
    type:Type 
    
class TransactionBase(TransactionCreate):
    id:int 
    account_id:int 
    user_id:int 
    class Config:
        orm_mode=True 
        
        
class AccountCreate(BaseModel):
    balance:float 
    
class AccountBase(AccountCreate):
    id:int 
    user_id:int 
    transactions:List[TransactionBase]
    class Config:
        orm_mode=True 

class UserCreate(BaseModel):
    username:str 
    password:str 
    
class UserBase(BaseModel):
    id:int 
    username:str 
    account:AccountBase
    #transactions:List[TransactionBase]=[]
    class Config:
        orm_mode=True 