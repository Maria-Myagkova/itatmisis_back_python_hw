# from dataclasses import dataclass
# from typing import List, Dict
# import time
# import random
# import statistics
# @dataclass
# class Result:
#     collection_type: str
#     size: int
#     position: str
#     sred_time: int
#
# @dataclass
# class Run:
#     step : int = 10
#     iterations: int = 100
#
#     def run_tests(self) -> List[Result]:
#         results = []
#
#         for size in range(0, 10000 + 1, self.step):
#             for c_type in ['dict', 'list']:
#                 for position in ['first', 'random', 'last']:
#                     if c_type == 'dict':
#                         collection = {i:i for i in range(size)}
#                     else:
#                         collection = list(range(size))
#
#                     # определяем какой элемент будем искать
#                     if size == 0 or position == 'first':
#                         element = 0
#                     elif position == 'last':
#                         element = size - 1
#                     else:
#                         element = random.randint(0, size - 1)
#                     times = []
#                     for i in range (self.iterations):
#                         start = time.perf_counter_ns()
#                         n = element in collection
#                         end = time.perf_counter_ns()
#                         times.append(end - start)
#                     sred_time: float = statistics.mean(times)
#                     results.append(Result(c_type, size, position, sred_time))
#                     print(f"{c_type} {size} {position}: {sred_time:.3f} ns")
#         return results
# run_0_0 = Run()
# results = run_0_0.run_tests()
# # print(results)
#
#

from dataclasses import dataclass
import requests
import json

@dataclass
class Request:
    method: str
    path: str
    proto: str
    headers: dict[str, str]
    bide: str
    @classmethod
    def from_str(cls, v:str) -> 'Request': #cls - ссылка на класс Request
        text = v.strip().split('\n')
        start_text = text[0].split()
        method = start_text[0]
        path = start_text[1]
        proto = start_text[2]
        headers = {}
        bide = ''
        is_bide = False

        for line in text[1:]:
            line = line.strip()
            if not line:
                is_bide = True
                continue
            if not is_bide:
                if ':' in line:
                    key, value = line.split(':', 1)
                    headers[key.strip()] = value.strip()
            else:
                bide += line
        return cls(method, path, proto, headers, bide)


    def to_str(self) -> str:
        result = f"{self.method} {self.path} {self.proto}\n"
        for key, value in self.headers.items():
            result += f"{key}: {value}\n"
        result += f'\n{self.bide}'
        return result



# http_string = """POST /users HTTP/1.1
# Host: example.com
# Content-Type: application/json
# Content-Length: 28
#
# {"name":"John","email":"john@example.com"}"""
# request_obj = Request.from_str(http_string)

# print(f"Method: {request_obj.method}")
# print(f"Path: {request_obj.path}")
# print(f"Headers: {request_obj.headers}")
# print(f"Body: {request_obj.bide}")
#

# print(request_obj.to_str())
