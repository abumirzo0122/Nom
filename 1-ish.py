import requests
import json

a = requests.get("https://jsonplaceholder.typicode.com/comments")
b = a.json()

c = []

for a in b:
    d = {
        "id":a["id"],
        "name":a["name"],
        "email":a["email"],
        "body":a["body"]
    }
    c.append(d)

with open("comments.json","w") as a:
    json.dump(c,a,indent=4)