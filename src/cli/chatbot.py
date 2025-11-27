"""Interactive RAG chatbot application."""
from src.rag.retriever import DocumentRetriever
from src.models.llm_client import LLMClient
from src.core.logger import setup_logger

logger = setup_logger(__name__)


class RAGChatbot:
    """RAG-based chatbot for answering questions."""

    def __init__(self):
        self.retriever = DocumentRetriever()
        self.llm = LLMClient()

    def answer_question(self, question: str) -> str:
        """Answer a question using RAG pipeline."""
        # Retrieve relevant documents
        documents, ids = self.retriever.retrieve(question)

        # Display retrieved chunks
        self.retriever.display_retrieved_chunks(documents, ids)

        # Prepare context
        context = self.retriever.prepare_context(documents)

        # Generate answer
        answer = self.llm.generate_answer(question, context)
        return answer

    def run(self) -> None:
        """Run interactive chatbot loop."""
        print("RAG Chatbot ready!")

        while True:
            try:
                question = input("\nAsk your question: ")

                if question.lower() in ["quit", "exit", "bye"]:
                    print("Goodbye!")
                    break

                if not question.strip():
                    continue

                answer = self.answer_question(question)

                print("\n--- ANSWER ---")
                print(answer)

            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                break
            except Exception as e:
                logger.error(f"Error processing question: {e}")
                print(f"An error occurred: {e}")
