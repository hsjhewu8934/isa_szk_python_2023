#import time

#time.sleep(2)
#import datetime

#print(datetime.datetime.now())

#import dzien_07_utils as utils
#from dzien_07_utils import (
#    powitaj,
#    oblicz_pole_prostokata
#) 

#from ip import *

#utils.powitaj("Irek")
#przywitaj()

#dodaj(1,2)
#powitaj("Irek")
#print(polacz_teksty("T1","T2"))

#print(oblicz_pole_prostokata(1,2))

import requests
#from rich import pretty
from rich import print as pr
from rich import print_json

api_url = "https://api.adviceslip.com/advice"
r = requests.get(api_url)
#print(r.status_code)
pr(r.status_code)
pr(r.content)
pr(r.json())
print_json(data=r.json())
from rich.pretty import pprint
pprint(r.json())

from rich.progress import track
import time

for step in track(range(10), description="[green]Processing..."):
    time.sleep(0.1)


fname ="a.py"
import os.path
if os.path.isfile(fname):
    with open("a.py","r") as file:
        dg = file.readlines()
        for i in range(len(dg)):
            print(f"Line {i}: {dg[i]}")
else:
    print(f"File {fname} not exists")
    



#from pathlib import Path
#my_file = Path("/path/to/file")
#if my_file.is_file():
    # file exists

with open("a.py","r") as file:
    code = file.read()
    dg = file.readlines()
#    print(content)

print(type(dg))

from rich.syntax import Syntax
from rich.console import Console

console = Console()

syntax = Syntax(code, "python", theme="monokai", line_numbers=True)
#console.print(syntax)

