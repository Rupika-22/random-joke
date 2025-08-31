import requests
import json
url="https://official-joke-api.appspot.com/random_joke"
opt="yes"
while opt=="yes":
    r=requests.get(url)
    re=r.json()
    f=json.dumps(re,indent=2)
    print(re["setup"])
    print(re["punchline"])
    opt=input("enter do u want to continue..(yes/no)?").lower()
