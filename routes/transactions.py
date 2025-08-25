from fastapi import APIRouter,Depends,status,HTTPException
from models.model import *
from database import *
from sqlalchemy.orm import Session 
from schemas import *
from security import *
transactions_router=APIRouter(prefix='/transactions',tags=['transactions'])


@transactions_router.post('/expense')
async def create_expense(req:TransactionCreate,
    db:Session=Depends(connect),
    user:User=Depends(get_current_active_user)
                         ):
    account=db.query(Account).filter(Account.user_id==user.id).first()
    if not account:
        raise HTTPException(
            detail='user does not have the account',
            status_code=404
        )
    if req.amount>account.balance:
        raise HTTPException(
            detail='you have overdrawan your account',
            status_code=405
        )
    transaction=Transaction(
        amount=req.amount,
        description=req.description,
        type=req.type,
        account_id=account.id,
        user_id=user.id
    )
    db.add(transaction)
    account.balance-=req.amount
    
    db.commit()
    db.refresh(transaction)
    return transaction

@transactions_router.post('/income')
async def create_income(req:TransactionCreate,
    db:Session=Depends(connect),
    user:User=Depends(get_current_active_user)
                         ):
    account=db.query(Account).filter(Account.user_id==user.id).first()
    if not account:
        raise HTTPException(
            detail='user does not have the account',
            status_code=404
        )
    
    transaction=Transaction(
        amount=req.amount,
        description=req.description,
        type=req.type,
        account_id=account.id,
        user_id=user.id
    )
    db.add(transaction)
    account.balance+=req.amount
    db.commit()
    db.refresh(transaction)
    return transaction