import os
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
KB_PATH = BASE_DIR / "data" / "knowledge_base.json"

class CyberGuardAssistant:
    """Bilingual cybersecurity assistant using a local knowledge base and Gemini API."""
    def __init__(self):
        with open(KB_PATH, "r", encoding="utf-8") as f:
            self.knowledge = json.load(f)

    def _retrieve_context(self, question):
        q = question.lower()
        matches = []
        for item in self.knowledge:
            searchable = " ".join([
                item.get("topic", ""),
                item.get("keywords", ""),
                item.get("description_ar", ""),
                item.get("description_en", ""),
                item.get("advice_ar", ""),
                item.get("advice_en", "")
            ]).lower()
            tokens = [t for t in re_tokens(q) if len(t) > 2]
            score = sum(1 for token in tokens if token in searchable)
            if score:
                matches.append((score, item))
        matches.sort(key=lambda x: x[0], reverse=True)
        return [item for _, item in matches[:4]]

    def answer(self, question, history=None):
        context_items = self._retrieve_context(question)
        context = json.dumps(context_items, ensure_ascii=False, indent=2)
        api_key = os.getenv("GEMINI_API_KEY", "").strip()

        if api_key:
            try:
                from google import genai
                client = genai.Client(api_key=api_key)
                system_prompt = f"""
You are CyberGuard AI, a careful bilingual cybersecurity education assistant.
Answer in the same language as the user (Arabic or English).
Stay within cybersecurity, digital safety, networking security, and privacy education.
Use the knowledge context below when relevant, but do not claim it contains facts it does not.
If the question is outside your scope, politely say you specialize in cybersecurity.
Never provide instructions that facilitate unauthorized access, credential theft, malware deployment,
evasion, or other cyber abuse. Redirect unsafe requests to defensive, legal guidance.
Do not invent facts. Explain uncertainty and recommend trusted professional help for active incidents.
Knowledge base context:
{context}
"""
                response = client.models.generate_content(
                    model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
                    contents=system_prompt + "\n\nConversation history:\n" +
                    json.dumps((history or [])[-6:], ensure_ascii=False) +
                    "\n\nUser question:\n" + question
                )
                return response.text or self._fallback(question, context_items)
            except Exception as exc:
                return self._fallback(question, context_items) + \
                    "\n\n*Note: The AI service could not be reached, so a local knowledge-base answer is shown.*"
        return self._fallback(question, context_items)

    def _fallback(self, question, items):
        if not items:
            return ("أنا CyberGuard AI، مساعد متخصص بالتوعية بالأمن السيبراني. "
                    "لم أجد موضوعاً مطابقاً في قاعدة المعرفة المحلية. جرّبي سؤالاً عن التصيد "
                    "الإلكتروني أو كلمات المرور أو البرمجيات الخبيثة أو جدار الحماية.\n\n"
                    "I specialize in cybersecurity education. I could not find a matching topic "
                    "in the local knowledge base. Try asking about phishing, passwords, malware, or firewalls.")
        # Provide concise bilingual result from the first best matching entry.
        item = items[0]
        return (
            f"### {item['topic']}\n\n"
            f"**بالعربية:** {item['description_ar']}\n\n"
            f"**نصيحة للحماية:** {item['advice_ar']}\n\n"
            f"**In English:** {item['description_en']}\n\n"
            f"**Protection tip:** {item['advice_en']}"
        )

def re_tokens(text):
    import re
    return re.findall(r"[\w\u0600-\u06FF]+", text.lower())
