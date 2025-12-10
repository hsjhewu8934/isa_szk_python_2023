from openai import AzureOpenAI
client = AzureOpenAI(
azure_endpoint="https://infroshare-project.openai.azure.com/",
api_key="E6a1fuhEJ7loZp1JGPhswksN5STZo7eOMwqBldRrl1SapVWU366LJQQJ99BLACYeBjFXJ3w3AAABACOGXftb",
api_version="2024-02-01"
)
response = client.chat.completions.create(
model="gpt-4o-mini",
messages=[
{"role": "user", "content": "Hello! My name is Jacek"},
],
temperature=0.7,
max_tokens=10
)
print(response.choices[0].finish_reason)
print(response.choices[0].message.content)

print("---")
response = client.chat.completions.create(
model="gpt-4o-mini",
messages=[
{"role": "user", "content": "Hello! My name is Jacek"},    
{"role": "user", "content": "What's my name?"},
],
temperature=0.7,
max_tokens=10
)
print(response.choices[0].finish_reason)
print(response.choices[0].message.content)

print("---")
response = client.chat.completions.create(
model="gpt-4o-mini",
messages=[
{"role": "user", "content": "Hello! My name is Jacek"},
{"role": "user", "content": "What's my name?"},
{"role": "user", "content": "How many messages was sent?"},
],
temperature=0.7,
max_tokens=10
)
print(response.choices[0].finish_reason)
print(response.choices[0].message.content)


