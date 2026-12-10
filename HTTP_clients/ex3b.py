from urllib import request


def last_modified(url: str) -> str:
    """
    Returns the Last-modified header for the URL
    or None if it doesn't exist.
    """
    # req = request.Request(url, method="HEAD")

    with request.urlopen(url) as response:
        return response.headers.get("Last-Modified")


print(last_modified("https://www.example.com"))