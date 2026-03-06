from fastapi import FastAPI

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


api = FastAPI(title="Dynamic Routing Practice")

@api.get('/')
def main_page():
    return "Welcome to Dynamic Routing Practice"

@api.get('/users')
def get_all_users():
    return users_db

@api.get('/users/{userid:int}')
def get_one_user(userid):
    try:
        user = list(filter(lambda x: x.get('user_id') == userid, users_db))[0]
        return user
    except IndexError:
        return {}

@api.get('/users/{userid:int}/name')
def get_user_name(userid):
    try:    
        user = list(filter(lambda x: x.get('user_id') == userid, users_db))[0]
        return {'name': user['name']}
    except IndexError:
        return {}
    
@api.get('/users/{userid:int}/subscription')
def get_user_subscription(userid):
    try:
        user = list(filter(lambda x: x.get('user_id') == userid, users_db))[0]
        return {'subscription': user['subscription']}
    except IndexError:
        return {}