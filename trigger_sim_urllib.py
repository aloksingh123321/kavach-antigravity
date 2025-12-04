import urllib.request
import json

url = "http://localhost:8000/sim/start"
try:
    req = urllib.request.Request(url, method='POST')
    with urllib.request.urlopen(req) as response:
        data = json.load(response)
        print(data)
except Exception as e:
    print(f"Error: {e}")
