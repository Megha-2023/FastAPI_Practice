from fastapi import FastAPI
from fastapi import Header
from pydantic import BaseModel
from typing import Optional

# database in form of dict to test endpoints
users_db = [
    {
        'user_id': 1,
        'name': 'Alice',
        'subscription': 'free tier'
    },
    {
        'user_id': 2,
        'name': 'Bob',
        'subscription': 'premium tier'
    },
    {
        'user_id': 3,
        'name': 'Clementine',
        'subscription': 'free tier'
    }
]

class User(BaseModel):
    userid: Optional[int]
    name: str
    subscription: str

class UpdateUser(BaseModel):
    name: Optional[str] = None
    subscription: Optional[str] = None

api = FastAPI(
    title="Dynamic Routing Practice",
    openapi_tags=[
        {
            "name": "Read",
            "description": "Functions to Read Data"
        },
        {
            "name": "Write",
            "description": "Functions to Write/Update Data"
        }
    ])

@api.get('/', tags=['Read'])
def main_page():
    """ Landing page."""
    return "Welcome to Dynamic Routing Practice"

@api.get('/users', tags=['Read'])
def get_all_users():
    return users_db

@api.get('/users/{userid:int}', tags=['Read'])
def get_one_user(userid):
    try:
        user = list(filter(lambda x: x.get('user_id') == userid, users_db))[0]
        return user
    except IndexError:
        return {}

@api.get('/users/{userid:int}/name', tags=['Read'])
def get_user_name(userid):
    try:    
        user = list(filter(lambda x: x.get('user_id') == userid, users_db))[0]
        return {'name': user['name']}
    except IndexError:
        return {}
    
@api.get('/users/{userid:int}/subscription', tags=['Read'])
def get_user_subscription(userid):
    try:
        user = list(filter(lambda x: x.get('user_id') == userid, users_db))[0]
        return {'subscription': user['subscription']}
    except IndexError:
        return {}


@api.get('/headers', tags=['Read'])
def get_headers(user_agent=Header(None)):
    return {'User-Agent': user_agent}


@api.put('/users', tags=['Write'])
def create_new_user(user: User):
    new_id = max(users_db, key=lambda u: u.get('user_id'))['user_id']
    new_user = {
        'user_id': new_id + 1,
        'name': user.name,
        'subscription': user.subscription
    }
    users_db.append(new_user)
    return new_user

@api.post('/users/{userid:int}', tags=['Write'])
def update_user(user: UpdateUser, userid):
    try:
        for original_user in users_db:
            if original_user.get('user_id') == userid:
                if user.name is not None:
                    original_user['name'] = user.name
                if user.subscription is not None:
                    original_user['subscription'] = user.subscription
        
        return original_user
    except IndexError:
        return {}
    
@api.delete('/users/{userid:int}', tags=['Write'])
def delete_user(userid):
    try:
        old_user = list(
            filter(lambda x: x.get('user_id') == userid, users_db)
        )[0]
        users_db.remove(old_user)
        return "{userid} Deleted Succesfully !"
    except IndexError:
        return {}
