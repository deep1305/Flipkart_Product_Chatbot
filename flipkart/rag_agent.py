from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware
from langgraph.checkpoint.memory import InMemorySaver
from langchain.tools import tool
from flipkart.config import Config
from utils.logger import get_logger
from utils.custom_exception import CustomException
import sys

logger = get_logger(__name__)

def build_flipkart_retriever_tool(retriever):

    @tool
    def flipkart_retriever_tool(query: str) -> str:
        """
        Retrieve top product reviews related to the user query.
        """
        try:
            logger.info(f"Retrieval tool called with query: '{query}'")
            docs = retriever.invoke(query)
            logger.info(f"Retrieved {len(docs)} document chunks from AstraDB.")
            return "\n\n".join(doc.page_content for doc in docs)
        except Exception as e:
            logger.error(f"Error in flipkart_retriever_tool: {str(e)}")
            raise CustomException("Failed to retrieve documents via retriever tool", e)

    return flipkart_retriever_tool


class RAGAgentBuilder:
    def __init__(self, vector_store):
        try:
            logger.info("Initializing RAGAgentBuilder...")
            self.vector_store = vector_store
            logger.info(f"Initializing Chat Model: {Config.RAG_MODEL}")
            self.model = init_chat_model(Config.RAG_MODEL)
        except Exception as e:
            logger.error(f"Failed to initialize RAGAgentBuilder: {str(e)}")
            raise CustomException("Failed to initialize RAGAgentBuilder", e)

    def build_agent(self):
        try:
            logger.info("Building RAG Agent...")
            retriever = self.vector_store.as_retriever(search_kwargs={"k": 3})
            flipkart_tool = build_flipkart_retriever_tool(retriever)

            logger.info("Creating agent with InMemorySaver checkpointer and SummarizationMiddleware...")
            agent = create_agent(
                model=self.model,
                tools=[flipkart_tool],
                system_prompt="""
                
                You're an e-commerce bot answering product-related queries 
                        based on reviews and titles.
                        
                        And To find the answers always use 
                        flipkart_retriever_tool
                        
                        if you do not know an 
                        answer politely say that 
                        i dont know the answer please 
                        contact our customer care +97 98652365.
                
                """,
                checkpointer=InMemorySaver(),
                middleware=[
                    SummarizationMiddleware(
                        model=self.model,
                        trigger=("messages", 10),
                        keep=("messages", 4),
                    )
                ],
            )
            logger.info("RAG Agent compiled successfully.")
            return agent
        except Exception as e:
            logger.error(f"Failed to compile RAG Agent: {str(e)}")
            raise CustomException("Failed to build/compile the RAG Agent", e)

