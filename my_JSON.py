#convert python to json
import json
data ={"name":"sandy","age":21,"city":"covai"}
json_string = json.dumps(data) #python dic to
print(json_string)
print(type(json_string))

#convert json to python
import json
json_data = '{"name":"sandy","age":21,"city":"covai"}'
python_data =json.loads(json_data)
print(python_data)
print(type(python_data))
print(python_data['age'])
print(python_data['city'])