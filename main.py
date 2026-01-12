import os
import time
import requests

# --- CONFIGURATION ---
ORION_URL = f"http://{os.getenv('ORION_HOST', '172.21.32.104')}:{os.getenv('ORION_PORT', '1026')}/ngsi-ld/v1/entities/{os.getenv('ENTITY_ID', 'urn:ngsi-ld:WasteContainer:67-49-e4-49-70-22-00-28')}"

# CORRECTED LINES BELOW:
# Use the NAME of the variable, not the value
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN') 
CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')

def check_waste_level():
    try:
        # 1. Get Data from Orion
        response = requests.get(ORION_URL, headers={"Accept": "application/ld+json"}, timeout=10)
        response.raise_for_status()
        data = response.json()

        # 2. Extract Values (Safe access)
        # Note: Depending on NGSI-LD format, value might be direct or inside 'value' dict
        current_level = data.get('fillingLevel', {}).get('value', 0)
        max_limit = data.get('maxFillingLevelThreshold', {}).get('value', 1.0)

        # 3. Compare and Alert
        if current_level >= max_limit:
            message = f"🚨 ALERT: Container Full!\nLevel: {current_level} (Threshold: {max_limit})\nID: {data.get('id')}"
            print(message)
            
            if BOT_TOKEN and CHAT_ID:
                requests.post(
                    f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
                    json={"chat_id": CHAT_ID, "text": message}
                )
        else:
            print(f"Container level is normal: {current_level}/{max_limit}")
    except Exception as e:
        print(f"Error checking status: {e}")

if __name__ == "__main__":
    print("Monitor started...")
    while True:
        check_waste_level()
        time.sleep(5)  # Check every 30 minutes