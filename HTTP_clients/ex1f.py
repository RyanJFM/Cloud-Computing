from urllib import request

# get the HTTP response
response = request.urlopen("http://eng.pdn.ac.lk/unknown")

# the status code
print("Status code:", response.status)
# the headers
print("\nResponse headers:")
for header, value in response.headers.items():
    print(header, ":", value)

# specifications of the response body
body = response.read()

print("\nBody size:", len(body))
print("Body type:", type(body))
# close the HTTP request
response.close()