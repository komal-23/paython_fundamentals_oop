# import math
import json
# x = math.sqrt(16)

jsonData =  '{ "name":"John", "age":30, "city":"New York"}'
y = json.loads(jsonData) # convert JSON string to Python

print(y['name']) #John

x = {
  "name": "John",
  "age": 30,
  "city": "New York"
}

ans = json.dumps(x) # convert Python to JSON string
print(ans) # {"name": "John", "age": 30, "city": "New York"}

type(ans) # <class 'str'>

# use four indents to make it easier to read the result:
print(json.dumps(x, indent=4))

# {
#     "name": "John",
#     "age": 30,
#     "city": "New York"
# }
