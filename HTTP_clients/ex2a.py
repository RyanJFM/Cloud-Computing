from urllib import request

#url = "https://www.duckduckgo.com/?q=University+of+Peradeniya"
url = "https://www.duckduckgo.com/?q=University+of+Peradeniya&format=json&pretty=1"

with request.urlopen(url) as query:
    print("Status:", query.status)

    headers = query.headers.items()

    body = query.read()

    print(body.decode("utf-8"))