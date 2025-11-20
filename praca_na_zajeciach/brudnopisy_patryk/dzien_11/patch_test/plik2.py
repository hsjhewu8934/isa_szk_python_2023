from plik1 import fetch_data_from_api


def call_api_for_user(user):
    if user is None:
        raise ValueError()
    return fetch_data_from_api()



