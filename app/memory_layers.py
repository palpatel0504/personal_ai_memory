from collections import deque

# Store last 10 items
working_memory = deque(maxlen=10)

def add_to_working_memory(text):
    working_memory.append(text)

def get_working_memory():
    return list(working_memory)