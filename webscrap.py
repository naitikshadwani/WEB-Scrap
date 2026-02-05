import requests
import json

def get_iphone_prices():
    url = "https://www.daraz.pk/smartphones/apple/"
    
    params = {
        "ajax": "true",
        "q": "iphone"
    }
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    response = requests.get(url, params=params, headers=headers)
    
    if response.status_code == 200:
        data = response.json()
        
        # Digging into the JSON structure
        items = data.get('mods', {}).get('listItems', [])
        
        print(f"{'Product Name':<50} | {'Price':<15}")
        print("-" * 70)
        
        for item in items:
            name = item.get('name')
            price = item.get('priceShow')
            print(f"{name[:48]:<50} | {price:<15}")
    else:
        print(f"Failed to fetch data. Status code: {response.status_code}")

get_iphone_prices()
