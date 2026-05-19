import hashlib
from langchain_astradb import AstraDBVectorStore
from langchain_huggingface import HuggingFaceEndpointEmbeddings
from flipkart.data_converter import DataConverter
from flipkart.config import Config
from utils.logger import get_logger
from utils.custom_exception import CustomException

logger = get_logger(__name__)

class DataIngestor:
    def __init__(self):
        try:
            logger.info("Initializing Hugging Face embeddings...")
            self.embedding = HuggingFaceEndpointEmbeddings(model=Config.EMBEDDING_MODEL)

            logger.info("Connecting to AstraDB Vector Store...")
            self.vstore = AstraDBVectorStore(
                embedding=self.embedding,
                collection_name="flipkart_langchain_v1",
                api_endpoint=Config.ASTRA_DB_API_ENDPOINT,
                token=Config.ASTRA_DB_APPLICATION_TOKEN,
                namespace=Config.ASTRA_DB_KEYSPACE
            )
        except Exception as e:
            logger.error(f"Failed to initialize DataIngestor: {str(e)}")
            raise CustomException("Failed to initialize DataIngestor", e)

    def ingest(self,load_existing=True, clear_db=False):
        try:
            if load_existing==True:
                logger.info("Loading existing vector store connection.")
                return self.vstore
            
            if clear_db:
                logger.info("Clearing existing data from AstraDB...")
                self.vstore.clear()
                logger.info("AstraDB collection cleared successfully.")
            
            logger.info("Converting CSV review data to Documents...")
            docs = DataConverter("data/flipkart_product_review.csv").convert()
            
            logger.info("Generating deterministic MD5 hashes for document IDs...")
            ids = [hashlib.md5(doc.page_content.encode("utf-8")).hexdigest() for doc in docs]
            
            logger.info(f"Adding/Upserting {len(docs)} documents to AstraDB...")
            self.vstore.add_documents(docs, ids=ids)
            logger.info("Successfully added documents to AstraDB.")

            return self.vstore
        except Exception as e:
            logger.error(f"Error occurred during data ingestion: {str(e)}")
            raise CustomException("Failed during database ingestion process", e)
    
if __name__=="__main__":
    try:
        logger.info("Running standalone data ingestion script...")
        ingestor = DataIngestor()
        
        # NOTE: Set clear_db=True ONCE to clean the 900 duplicates currently in your AstraDB.
        # In production/professional settings, keep clear_db=False to only perform upserts.
        print("Ingesting unique data with deterministic IDs...")
        ingestor.ingest(load_existing=False, clear_db=False)
        print("Ingestion completed successfully!")
    except Exception as e:
        print(f"Ingestion failed! Check logs for details. Error: {e}")