from urllib import request
from urllib.parse import quote_plus

search_term = "Rocco's basilisk"

encoded_term = quote_plus(search_term)

url = "https://www.duckduckgo.com/?q=" + encoded_term

print(url)

response = request.urlopen(url)

body = response.read()

# print(body.decode("utf-8"))

response.close()