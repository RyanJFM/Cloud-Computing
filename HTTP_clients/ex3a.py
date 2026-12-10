from urllib import request
from urllib.parse import urlencode
import json
from typing import List


def ddg_query(search_term: str, nr_results: int) -> List[str]:
    """
    Extracts the top 'nr_results' number of URLs from the response.
    Returns extracted URLs as a list.
    """

    # Encode the search query
    params = urlencode({
        "q": search_term,
        "format": "json",
        "pretty": "1"
    })

    # Construct the API URL
    url = "https://api.duckduckgo.com/?" + params

    # Send GET request
    with request.urlopen(url) as response:
        body = response.read()

    # Convert JSON response into a Python dictionary
    data = json.loads(body.decode("utf-8"))

    # Extract URLs
    urls = []

    def extract_urls(items):
        for item in items:
            if isinstance(item, dict):
                if item.get("FirstURL"):
                    urls.append(item["FirstURL"])

                if "Topics" in item:
                    extract_urls(item["Topics"])

    extract_urls(data.get("RelatedTopics", []))

    return urls[:nr_results]


print(ddg_query("University of Peradeniya", 1))