import requests
from googletrans import Translator
translator = Translator()

url = "https://last-airbender-api.fly.dev/api/v1/characters"
response = requests.get(url)


if response.status_code == 200:
    res = response.json()
    for item in res:
        print("Before translation:\n", item)
        try:
            item['name'] = translator.translate(item['name'], dest='pt').text
            item['affiliation'] = translator.translate(item['affiliation'], dest='pt').text
            print("After translation:\n", item)
        except Exception as e:
            if 'affiliation' in str(e) or 'name' in str(e):
                print('Translation failed:', e)
            else:
                print("Error translating item:", e)
        print("\n")
else:
    print("Error getting Avatar informations:", response.status_code)