from ollama import Client
from vami.config import (
    OLLAMA_HOST,
    EMBEDDING_MODEL,
    TUNNEL_TOKEN
)

class EmbeddingService:
    def __init__(self):
        self.client = Client(
            host=OLLAMA_HOST,
            headers={
                "Authorization":(
                    f"Bearer {TUNNEL_TOKEN}"
                )
            }
            )
        
    def generate(self,text:str)->list[float]:
        response = self.client.embed(
            model=EMBEDDING_MODEL,
            input=text
        )
        return response.embeddings[0]