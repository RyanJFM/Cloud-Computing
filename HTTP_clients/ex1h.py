from urllib import request

url = "https://ta.wikipedia.org/wiki/%E0%AE%9A%E0%AE%BF%E0%AE%99%E0%AF%8D%E0%AE%95%E0%AE%B3%E0%AE%AE%E0%AF%8D"

req = request.Request(
    url,
    headers={
        "User-Agent": "CloudComputing3040-Exercise/1.0 (Python urllib)"
    }
)

response = request.urlopen(req)

body = response.read()

print(body.decode("utf-8"))

response.close()