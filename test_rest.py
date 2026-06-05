import urllib.request
import urllib.parse
import json
import base64

API_KEY = "aNQojwGzi6K6FI8x9Mpl"
PROJECT_NAME = "fruits-and-vegetables-yz9mm"
MODEL_VERSION = 1
CONFIDENCE = 40
OVERLAP = 30

def test_roboflow_rest():
    # Load a test image (e.g., apple.jpg)
    try:
        with open("apple.jpg", "rb") as f:
            image_bytes = f.read()
    except Exception as e:
        print("Cannot read apple.jpg:", e)
        return

    # Build the URL
    base_url = f"https://detect.roboflow.com/{PROJECT_NAME}/{MODEL_VERSION}"
    params = urllib.parse.urlencode({
        "api_key": API_KEY,
        "confidence": CONFIDENCE,
        "overlap": OVERLAP
    })
    url = f"{base_url}?{params}"

    # Make the request
    try:
        req = urllib.request.Request(url, data=image_bytes, headers={'Content-Type': 'application/x-www-form-urlencoded'})
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode())
            print(json.dumps(result, indent=2))
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    test_roboflow_rest()
