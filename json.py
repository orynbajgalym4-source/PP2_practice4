#fisrt example
import json

# Python-объект (содержит строку, словарь, кортеж и None)
data = ['foo', {'bar': ('baz', None, 1.0, 2)}]

# Превращаем в JSON-строку
json_string = json.dumps(data)
print(json_string) 

#second example
import json

json_input = '{"name":"John", "age":30, "city":"New York"}'
y = json.loads(json_input)
print(y["age"])
#third example
import json

data = {
    "name": "John",
    "age": 30,
    "city": "New York"
}

# Сериализация с отступом в 4 пробела и сортировкой ключей по алфавиту
print(json.dumps(data, indent=4, sort_keys=True))
#fourth example
import json
from io import StringIO

io_file = StringIO()
data_to_save = ['streaming API']

json.dump(data_to_save, io_file)

print(io_file.getvalue())
#fifth example
import json
from io import StringIO
source_file = StringIO('["streaming API"]')
data = json.load(source_file)

print(data[0])