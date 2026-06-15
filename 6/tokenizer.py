# pip install tiktoken
import tiktoken

encoding = tiktoken.get_encoding("o200k_base")

request = "Почему языковые модели считают токены, а не слова?"
response = "Языковые модели считают токены, а не слова, потому что так удобнее обрабатывать разные языки, знаки препинания и части слов."

request_ids = encoding.encode(request)
response_ids = encoding.encode(response)

print("Request token IDs:", request_ids)
print("Response token IDs:", response_ids)
print("prompt:", len(request_ids), ", ", "completion:", len(response_ids), ", ""total:", len(request_ids) + len(response_ids))

print("Decode check:")
print(encoding.decode(request_ids))
print(encoding.decode(response_ids))