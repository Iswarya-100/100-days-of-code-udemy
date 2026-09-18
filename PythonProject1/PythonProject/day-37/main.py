import requests
from datetime import datetime

USERNAME = "iswarya"
TOKEN = "arise_and_shine"
GRAPH_ID = "cycling137"

# TODO : login to pixe.la

pixela_endpoint = "https://pixe.la/v1/users"

user_params = {
    "token" : TOKEN,
    "username" : USERNAME,
    "agreeTermsOfService" : "yes",
    "notMinor" : "yes"
}

# response = requests.post(url=pixela_endpoint, json=user_params)
# print(response.text)

# TODO : add a graph

graph_endpoint = f"https://pixe.la/v1/users/{USERNAME}/graphs"

graph_params = {
    "id" : GRAPH_ID,
    "name" : "myGraph",
    "unit" : "km",
    "type" : "float",
    "color" : "ajisai",
}

headers = {
    "X-USER-TOKEN" : TOKEN
}

# response = requests.post(url=graph_endpoint, json=graph_params, headers=headers)
# print(response.text)

# TODO : Add a pixel

# https://pixe.la/v1/users/iswarya/graphs/cycling137

pixel_endpoint = f"https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}"

today = datetime.now().strftime(format="%Y%m%d")

pixel_params = {
    "date" : today,
    "quantity" : "10.5"
}

response = requests.post(url=pixel_endpoint, json=pixel_params, headers=headers)
print(response.text)

update_endpoint = f"https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}/{today}"

update_params = {
    "quantity" : "50.5"
}

response = requests.put(url=update_endpoint, json=update_params, headers=headers)
print(response.text)

delete_endpoint = f"https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}/{today}"

response = requests.delete(url=delete_endpoint, headers=headers)
print(response.text)