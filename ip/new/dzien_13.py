import random

def operation(shoud_i_print,should_add_element):
    l=[]
    if shoud_i_print:
        print("Hej")
    if should_add_element:
        l.append(random.randint(1,7))
    return 1
