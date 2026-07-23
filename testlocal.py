from langchain_ollama import ChatOllama

# Replace with the actual local IP address of your server Mac
SERVER_IP = "mmbp.local"

# gemma3n:e4b    15cb39fd9394    7.5 GB
# gemma3:4b      a2af6cc3eb7f    3.3 GB
# gemma4:e4b     c6eb396dbd59    9.6 GB
# gpt-oss:20b    17052f91a42e    13 GB
# gemma4:31b     6316f0629137    19 GB

llm = ChatOllama(
    model="gemma3:270m", # Your model name
    base_url=f"http://{SERVER_IP}:11434"
)

# Test the connection
response = llm.invoke("Hello! Can you hear me from the other Mac?")
print(response)