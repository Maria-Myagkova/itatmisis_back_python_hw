# import requests
# r = requests.get("https://www.google.com", params = {"q": "Python"}, headers={"User-Agent": "Mozilla/5.0"})
# print(r.request.url, r.request.headers, r.status_code)
# print(r.content)
# for header in r.headers:
#     print(f"{header}: {r.headers[header]}", end ='\n\n' )
# #r.request.headers — это то, что мы отправили (исходящие заголовки).
# #r.headers — это то, что мы получили от сервера (входящие заголовки).
#
# import json
# a = {"Russia": "Moscow", "USA":"Washington"}
# print(json.dumps(a))
# # в обратную сторону:
# data = json.loads('["key1", 123, null]')
# print(data)

import requests # Импортируем библиотеку для HTTP-запросов

resp = requests.get("https://httpbin.org/get")# Отправляем GET-запрос к тестовому API
print(resp.json()) # Парсим JSON-ответ и выводим его содержимое

import requests
import json
payload = {"Mscw":"Rus", "Wshngtn":"USA"}
data = json.dumps(payload)
resp = requests.post("https://httpbin.org/post", data = data, headers = {"Content-Type": "application/json"})
print(resp.json())

import sys
domain = sys.argv[1]

# REST API


# PYDANTIC
# валидирует типы