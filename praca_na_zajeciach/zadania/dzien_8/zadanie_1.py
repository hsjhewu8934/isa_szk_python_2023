def get_list_element(lst, index):
    if not isinstance(lst, list):
        print("To nie jest lista")
        return
    try:
        return lst[index]
    except IndexError:
        print("Nieprawidlowy index")


get_list_element("asd", 0)
