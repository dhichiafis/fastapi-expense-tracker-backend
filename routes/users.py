from fastapi import APIRouter,Depends,status 
from models.model import *
from schemas import *
from database import *
from security import *


users_router=APIRouter(prefix='/users',tags=['users'])


@users_router.post('/new',response_model=UserBase)
async def create_new_user(req:UserCreate,db:Session=Depends(connect)):
    user_db=db.query(User).filter(User.username==req.username).first()
    if user_db:
        raise HTTPException(
            detail='user does not exist',
            status_code=403
        )
    password=get_password_hash(req.password)
    user=User(username=req.username,password=password)
    db.add(user)
    db.flush()
    account=Account(balance=0.0,user_id=user.id)
    db.add(account)
    db.commit()
    db.refresh(user)
    return user 


@users_router.post("/token")
async def login_for_access_token(
    form_data:OAuth2PasswordRequestForm=Depends(),
    db:Session=Depends(connect)
) -> Token:
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return Token(access_token=access_token, token_type="bearer")



@users_router.get('/all',response_model=List[UserBase])
async def get_all_user(db:Session=Depends(connect)):
    return db.query(User).all()

@users_router.get('/{id}')
async def get_user(id:int,db:Session=Depends(connect)):
    return db.query(User).filter(User.id==id).first()

@users_router.get("/users/me/", response_model=UserBase)
async def read_users_me(
    current_user:User=Depends(get_current_active_user),
):
    return current_user

