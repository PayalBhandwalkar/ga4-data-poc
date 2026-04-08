import requests

MEASUREMENT_ID = "G-KYKZQ520JG"   
API_SECRET = "KjQ2clarRzKw1M3Mtbet-A"    

url = f"https://www.google-analytics.com/mp/collect?measurement_id={MEASUREMENT_ID}&api_secret={API_SECRET}"

payload = {
    "client_id": "123456.7891011",
    "events": [
        {
            "name": "purchase",
            "params": {
                "value": 100,
                "currency": "USD",
                "engagement_time_msec": 100
            }
        }
    ]
}

response = requests.post(url, json=payload)

print("Status:", response.status_code)
