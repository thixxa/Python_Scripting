# get pull request information from the Github API

import requests

# kubernets pull API = "api.github.com/repos/kubernetes/kubernetes/pulls"

response = requests.get("https://api.github.com/repos/kubernetes/kubernetes/pulls") # to get the pull request information from the Github API

complete_details = response.json() # to print the pull request information in JSON format, this automatically converts the JSON response to a Python dictionary
print(response.status_code) # to print the status code of the response

print(complete_details[0]['id']) # to print the id of the first pull request
print(complete_details[4]['user']['login']) # to print the login of the user who created the fifth pull request

for i in range(len(complete_details)):
    print(complete_details[i]['title']) # to print the title of each pull request