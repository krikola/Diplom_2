import requests
from data.api import Endpoints


def creating_new_user(payload):
    response = requests.post(Endpoints.CREATING_USER,json=payload)
    return response

def login_user(payload):
    response = requests.post(Endpoints.LOGIN_USER, json=payload)
    return response

def create_order(payload, access_token = None):
    headers = {}
    if access_token:
        headers["Authorization"] = f"Bearer {access_token}"
    response = requests.post(Endpoints.CREATE_ORDER, json=payload,headers=headers)
    return response

def get_ingredients():
    response = requests.get(Endpoints.GET_INGREDIENTS)
    return response

def delete_user(access_token):
    headers = {"Authorization": f"Bearer {access_token}"}
    response = requests.delete(Endpoints.DELETE_USER, headers=headers)
    return response