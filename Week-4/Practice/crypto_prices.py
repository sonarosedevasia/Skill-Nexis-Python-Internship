
import requests

url = "https://api.coingecko.com/api/v3/simple/price"

params = {
    "ids": "bitcoin,ethereum,dogecoin",
    "vs_currencies": "usd,inr"
}

try:
    response = requests.get(url, params=params, timeout=30)

    if response.status_code == 200:
        data = response.json()

        print("\n===== LIVE CRYPTOCURRENCY PRICES =====")

        for coin, prices in data.items():
            print(f"\n{coin.capitalize()}")
            print(f"Price in USD: ${prices['usd']}")
            print(f"Price in INR: Rs. {prices['inr']}")

    else:
        print("Failed to retrieve cryptocurrency prices.")

except requests.exceptions.RequestException as e:
    print("Connection error:", e)
