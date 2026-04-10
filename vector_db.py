from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct

class QdrantStorage:

    def __init__(self, url="http://localhost:6333", collection="docs", dim=384):
        self.client = QdrantClient(url=url, timeout=30)
        self.collection = collection

        if not self.client.collection_exists(self.collection):
            self.client.create_collection(
                collection_name=self.collection,
                vectors_config=VectorParams(
                    size=dim,
                    distance=Distance.COSINE
                )
            )
    def upsert(self, ids, vectors, payloads):
        points = [PointStruct(id=ids[i], vector=vectors[i], payload=payloads[i]) for i in range(len(ids))]
        self.client.upsert(
            collection_name=self.collection,
            points=points
        )

    def search(self, query_vector, top_k: int = 5):
        results = self.client.query_points(
            collection_name=self.collection,
            query=query_vector,
            #with_payload=True,
            limit=top_k
        )
        results_list = []
        source_count = {}  # optional: limit number of chunks per PDF

        for r in results.points:
            payload = r.payload or {}
            text = payload.get("text", "")
            source = payload.get("source", "")

            if text:
                # optional: limit chunks per PDF to 2
                if source_count.get(source, 0) < 2:
                    results_list.append({"text": text, "source": source})
                    source_count[source] = source_count.get(source, 0) + 1

        # Now split into contexts and sources when returning
        contexts = [r["text"] for r in results_list]
        sources = [r["source"] for r in results_list]

        return {"contexts": contexts, "sources": sources}