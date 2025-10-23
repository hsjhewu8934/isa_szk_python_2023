import requests
from rich.console import Console


response = requests.get("https://type.fit/api/quotes")

console = Console()

console.print(response.text)

