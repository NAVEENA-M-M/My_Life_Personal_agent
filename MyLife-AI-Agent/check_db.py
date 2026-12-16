
from database.db import get_messages

messages = get_messages()

print("Total saved messages:", len(messages))

for message in messages:
    print(message["role"], ":", message["content"])
