from ai.rag.retriever import Retriever
from ai.rag.prompt_builder import PromptBuilder
from ai.rag.generator import GeminiGenerator
from ai.rag.memory import ConversationMemory
from ai.rag.confidence import ConfidenceChecker
from ai.rag.validator import AnswerValidator


class RAGPipeline:

    def __init__(self):
        self.retriever = Retriever()
        self.prompt_builder = PromptBuilder()
        self.generator = GeminiGenerator()
        self.memory = ConversationMemory()
        self.validator = AnswerValidator()

    def ask(
        self,
        question: str,
        document_name: str | None = None,
        page_number: int | None = None,
    ):

        # Retrieve relevant chunks
        documents = self.retriever.retrieve(
            question=question,
            document_name=document_name,
            page_number=page_number,
        )

        if (
            not ConfidenceChecker.is_confident(documents)
            or
            not self.validator.is_confident(question, documents)
        ):
            return {
                "answer": "I could not find enough information in the uploaded documents.",
                "sources": [],
            }

        # Build prompts
        system_prompt, user_prompt = self.prompt_builder.build(
            question,
            documents
        )

        # Generate answer
        answer = self.generator.generate(
            system_prompt,
            user_prompt
        )

        # Prepare citations
        unique_sources = {}

        for doc in documents:
            key = (doc["document"], doc["page"])

            if key not in unique_sources:
                unique_sources[key] = {
                    "document": doc["document"],
                    "page": doc["page"]
                }

        sources = list(unique_sources.values())

        return {
            "question": question,
            "answer": answer,
            "sources": sources
        }