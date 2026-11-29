import json

p = {
    "id":100,
    "name":"Mouse",
    "price": 500,
    
}

json_string=json.dumps(p)
print(type(json_string))
print(json_string)


po = json.loads(json_string)
print("*"*10)
print(type(po))
print(po)