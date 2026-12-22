import uuid
import chromadb
from datetime import datetime,timezone
from vami.config import (
    CHROMA_DB_PATH,
    MEMORY_COLLECTION,
    MEMORY_SEARCH_LIMIT
)

from vami.memory.embeddings import EmbeddingService

class SemanticMemory:
    def __init__(self):
        self.embedding_service = EmbeddingService()
        self.client = chromadb.PersistentClient(path=CHROMA_DB_PATH)
        self.collection = self.client.get_or_create_collection(
            name=MEMORY_COLLECTION,
            configuration={
                "hnsw":{
                    "space":"cosine"
                }
            }
        )
    def remember(self,content:str)->str:
        memory_id = str(uuid.uuid4())
        embedding = self.embedding_service.generate(
            content
        )
        self.collection.add(
            ids=[memory_id],
            documents=[content],
            embeddings=[embedding],
            metadatas=[
                {
                   "type":"semantic",
                   "created_at":datetime.now(
                       timezone.utc
                   ).isoformat()
                }
            ]
        )
        return memory_id
    
    def recall(self,query:str,limit:int=MEMORY_SEARCH_LIMIT)->list[dict]:
        count = self.collection.count()
        if count == 0:
            return []
        
        embedding=self.embedding_service.generate(
            query
        )
        
        results = self.collection.query(
            query_embeddings=embedding,
            n_results=min(limit,count),
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )
        memories=[]
        for index,document in enumerate(
            results["documents"][0]
        ):
            distance = results['distances'][0][index]
            memories.append({
                "id":results["ids"][0][index],
                "content":document,
                "metadata":results["metadatas"][0][index],
                "distance":distance,
                "similarity":1-distance,
            }
            )
        return memories
    
    def count(self)->int:
        return self.collection.count()
    
    def forget(self,memory_id:str):
        self.collection.delete(ids=[memory_id])
            
        