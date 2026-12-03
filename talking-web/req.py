import requests
s = requests.Session()

url = "http://challenge.localhost/"
r = s.get(url)

print(r.content)