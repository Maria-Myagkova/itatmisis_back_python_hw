import sys
import requests
import json

target = sys.argv[1]
url = f'http://ip-api.com/json/{target}'
response = requests.get(url) # отправили запрос и ПОЛУЧИЛИ ответ
data = response.json() # - это метод библиотеки requests; перевод из json в словарь python
if data['status'] != 'success':
    print('Ошибка')
    sys.exit(1)

green = '\033[92m'
yellow = '\033[93m'
cyan = '\033[96m'
reset = '\033[0m'
print(f"Address: {green}{data['country']} {reset} {data['regionName']} {data['city']}")
print(f"Coordinates: {yellow}{data['lat']},{data['lon']} {reset} (https://yandex.ru/maps/?ll={data['lon']}%2C{data['lat']}&z=16)")
print(f"Organization: {data['isp']}, {cyan}{data['org']} {reset}, {data['as']}")