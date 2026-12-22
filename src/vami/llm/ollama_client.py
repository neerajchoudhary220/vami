from typing import Iterator
from ollama import Client

from vami.config import (
    OLLAMA_HOST,
    LLM_MODEL,
    TUNNEL_TOKEN
)


class OllamaService:

    def __init__(self):
        self.client = Client(
            host=OLLAMA_HOST,
            headers={
                "Authorization": f"Bearer {TUNNEL_TOKEN}"
            }
        )

    def chat(
        self,
        prompt: str,
        system: str = "",
        output_format=None,
        stream: bool = False
    ) -> str | Iterator[str]:

        response = self.client.chat(
            model=LLM_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": system
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            stream=stream,
            format=output_format,
            options={
                "temperature": 0.1,
                "num_ctx": 8192
            }
        )

        if stream:
            return self._stream_response(response)

        return response.message.content or ""

    def _stream_response(
        self,
        response
    ) -> Iterator[str]:

        for chunk in response:
            content = chunk.message.content

            if content:
                yield content