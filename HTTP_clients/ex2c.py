from urllib.parse import quote_plus

search_term = "வணக்கம்"

encoded_term = quote_plus(search_term)

print(encoded_term)