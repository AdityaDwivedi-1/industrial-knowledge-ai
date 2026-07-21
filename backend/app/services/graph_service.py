import json
import os

from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def extract_graph_from_text(text: str):

    prompt = f"""
Extract entities and relationships from the text.

Return ONLY valid JSON.

Format:

{{
    "entities":[
        {{
            "name":"Pump",
            "type":"Equipment"
        }}
    ],
    "relationships":[
        {{
            "source":"Pump",
            "relation":"CONNECTED_TO",
            "target":"Motor"
        }}
    ]
}}

Text:

{text}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return json.loads(response.choices[0].message.content)