users = [
    {"name": "Ala", "age": 19, "active": True},
    {"name": "Tomek", "age": 15, "active": True},
    {"name": "Ola", "age": 25, "active": False},
    {"name": "Jan", "age": 30, "active": True},
]

def filter_active_adults(users: list[dict]) -> list[str]:
    active_adults = filter(lambda user: user["age"] >= 18 and user["active"], users)
    names = map(lambda user: user["name"], active_adults)

    return list(names)


print(filter_active_adults(users))
