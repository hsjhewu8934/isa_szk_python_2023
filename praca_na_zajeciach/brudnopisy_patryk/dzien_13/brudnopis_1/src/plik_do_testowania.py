import random


def operation(should_i_print, should_add_element):
    l = []
    if should_i_print:
        print("Hej")
    
    if should_add_element:
        l.append(random.randint(1, 7))
    
    return l
