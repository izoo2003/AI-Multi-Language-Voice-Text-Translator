import requests
import urllib.parse

text = "Hello, how are you?"
source = "en"
target = "es"

url = f"https://api.mymemory.translated.net/get?q={urllib.parse.quote(text)}&langpair={source}|{target}"

response = requests.get(url)
data = response.json()

# Extract the translated text only
translated_text = data["responseData"]["translatedText"]

print("Translated Text:", translated_text)
