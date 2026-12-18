from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

documents = [
    "Virat Kohli smashed a brilliant century to anchor India's chase in the final overs.",
    "The fast bowler delivered a lethal yorker that shattered the middle stump.",
    "A stunning diving catch at backward point turned the momentum of the match.",
    "Test cricket demands immense patience, stamina, and mental toughness over five days.",
    "The team won the T20 thriller by three wickets with just two balls to spare."
]

query = 'tell me about T20'

doc_embeddings = embedding.embed_documents(documents)
query_embedding = embedding.embed_query(query)

scores = cosine_similarity([query_embedding], doc_embeddings)[0]
# print(scores)

index , score = sorted(list(enumerate(scores)), key=lambda x:x[1])[-1]

print(query)
print(documents[index])
print("similarity score is: ", score)
