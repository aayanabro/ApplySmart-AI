import pandas as pd
import chromadb
import uuid
import os

class Portfolio:
    def __init__(self, file_path=None):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        if file_path is None:
            self.file_path = os.path.join(current_dir, "my_portfolio.csv")
        else:
            self.file_path = os.path.abspath(file_path)

        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"Could not find the CSV file at: {self.file_path}")
            
        self.data = pd.read_csv(self.file_path)
        self.chroma_client = chromadb.PersistentClient('vectorstore')
        self.collection = self.chroma_client.get_or_create_collection(name="portfolio")

    def load_portfolio(self):
        # Only load if the collection is empty
        if self.collection.count() == 0:
            for _, row in self.data.iterrows():
                self.collection.add(
                    documents=row["Techstack"],
                    metadatas={"links": row["Links"]},
                    ids=[str(uuid.uuid4())]
                )

    def query_links(self, skills):
        # skills is usually a list, Chroma needs a string or list of strings
        query_text = ", ".join(skills) if isinstance(skills, list) else skills
        results = self.collection.query(query_texts=[query_text], n_results=2)
        return results.get('metadatas', [])