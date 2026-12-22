from vami.llm.ollama_client import OllamaService

service = OllamaService()

response = service.chat(
    prompt="My name is neeraj choudhary",
    system="You are a helpful assistant.",
)

print(response)