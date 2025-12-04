import requests
try:
    response = requests.post('http://localhost:8000/sim/start')
    print(response.json())
except Exception as e:
    print(f"Error: {e}")
