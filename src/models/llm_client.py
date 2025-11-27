"""LLM client for generating responses."""
from openai import OpenAI
from src.core.config import Config
from src.core.logger import setup_logger

logger = setup_logger(__name__)


class LLMClient:
    """Manages OpenAI API interactions."""

    def __init__(self):
        Config.validate()
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY)

    def generate_answer(
        self,
        question: str,
        context: str,
        model: str = Config.LLM_MODEL,
        max_tokens: int = Config.LLM_MAX_TOKENS,
        temperature: float = Config.LLM_TEMPERATURE,
    ) -> str:
        """Generate answer using LLM based on context."""
        prompt = self._build_prompt(question, context)

        try:
            response = self.client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=max_tokens,
                temperature=temperature,
            )
            answer = response.choices[0].message.content
            logger.info("Generated answer successfully")
            return answer
        except Exception as e:
            logger.error(f"Failed to generate answer: {e}")
            return f"Error generating response: {str(e)}"

    @staticmethod
    def _build_prompt(question: str, context: str) -> str:
        """Build prompt for LLM."""
        return f"""Answer the question based on the provided context. If the question mentions specific terms that aren't explicitly in the context, look for related concepts.

Context:
{context}

Question: {question}

Answer:"""
