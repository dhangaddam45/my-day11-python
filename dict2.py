import requests


response = requests.get("http://api.github.com/repos/kubernetes/kubernetes/pulls")

print(response.json())#

print(response.status_code)#

complete_details =response.json()

for i in range(len(complete_details)):
    print(complete_details[i]["user"]["login"])