import requests

import json

try:
    response=requests.get("https://dummyjson.com/products")
    data=response.json()
    with open("product.json","w") as f:
        json.dump(data,f,indent=5)
        print("success")

except Exception as e:
    print(e)   