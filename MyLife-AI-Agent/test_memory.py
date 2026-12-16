
from database.db import save_memory, get_memories

# Save a test memory
save_memory("Personal", "My name is Naveena.")

# Retrieve saved memories
memories = get_memories()

print("MyLife Long-Term Memory")
print("-----------------------")

for memory in memories:
    print(memory["category"], ":", memory["content"])
