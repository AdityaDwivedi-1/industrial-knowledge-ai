"""
Builds prompts for the LLM using retrieved context.
"""

from typing import List

class PromptBuilder:

    SYSTEM_PROMPT = """
...
"""

    def build(self, question, retrieved_chunks):

        context = ""

        for i, chunk in enumerate(retrieved_chunks, 1):

            context += f"""
Document {i}

Document:
{chunk["document"]}

Page:
{chunk["page"]}

Content:
{chunk["text"]}

-----------------------------------
"""

        user_prompt = f"""
Context:

{context}

Question:

{question}
"""

        return self.SYSTEM_PROMPT, user_prompt