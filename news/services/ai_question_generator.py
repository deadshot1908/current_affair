
import os
import json
import re
from google import genai

# Configure Gemini
API_KEY=os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)


def safe_json_parse(text):
    if not text:
        raise ValueError("Empty response from AI")

    # Try direct JSON
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Extract JSON block
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return json.loads(match.group())

    raise ValueError("No valid JSON found in AI response")


def generate_mcqs(article_text, language="en"):
    prompt = build_mcq_prompt(article_text, language)

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
        },
    )

    return safe_json_parse(response.text)

def generate_subjectives(article_text, language="en"):
    prompt = build_subjective_prompt(article_text, language)

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
        },
    )

    return safe_json_parse(response.text)


def build_mcq_prompt(article_text, language="en"):
    article_text = article_text[:3000]

    if language == "hi":
        instruction = """
आप एक UPSC स्तर के करंट अफेयर्स प्रश्न निर्माता हैं।
नीचे दिए गए समाचार लेख के आधार पर ठीक 3 बहुविकल्पीय प्रश्न (MCQ) बनाइए।

नियम:
- प्रश्न केवल लेख पर आधारित हों
- कठिनाई स्तर: UPSC Prelims
- प्रत्येक प्रश्न में 4 विकल्प (A, B, C, D) हों
- केवल एक विकल्प सही हो
- प्रत्येक प्रश्न का संक्षिप्त स्पष्टीकरण दें

उत्तर STRICT JSON में दें:

{
  "mcqs": [
    {
      "question": "",
      "options": {
        "A": "",
        "B": "",
        "C": "",
        "D": ""
      },
      "correct_option": "A",
      "explanation": ""
    }
  ]
}
"""
    else:
        instruction = """
You are an expert UPSC current affairs question setter.

Based on the news article below, generate EXACTLY 3 multiple-choice questions.

Rules:
- Questions must be strictly based on the article
- Difficulty level: UPSC Prelims
- Each question must have 4 options (A, B, C, D)
- Only ONE option must be correct
- Provide a short explanation for each answer

Return STRICT JSON only in this format:

{
  "mcqs": [
    {
      "question": "",
      "options": {
        "A": "",
        "B": "",
        "C": "",
        "D": ""
      },
      "correct_option": "A",
      "explanation": ""
    }
  ]
}
"""

    return f"""{instruction}

ARTICLE:
\"\"\"
{article_text}
\"\"\"
"""


def build_subjective_prompt(article_text, language="en"):
    article_text = article_text[:4000]

    if language == "hi":
        instruction = """
आप एक करंट अफेयर्स प्रश्न निर्माता हैं।

नीचे दिए गए समाचार लेख के आधार पर ठीक 3 एक-शब्द उत्तर वाले प्रश्न बनाइए।

नियम:
- उत्तर 1 से 3 शब्दों का होना चाहिए
- उत्तर लेख में स्पष्ट रूप से मौजूद होना चाहिए
- कोई विश्लेषणात्मक या राय आधारित प्रश्न नहीं
- प्रश्न तथ्यात्मक हों

उत्तर STRICT JSON में दें:

{
  "one_word_questions": [
    {
      "question": "",
      "answer": ""
    }
  ]
}
"""
    else:
        instruction = """
You are a current affairs question setter.

Based on the news article below, generate EXACTLY 3 one-word answer questions.

Rules:
- Answers must be factual
- Answers must be 1 to 3 words only
- Answers must appear explicitly in the article
- No opinion-based or analytical questions

Return STRICT JSON only in this format:

{
  "one_word_questions": [
    {
      "question": "",
      "answer": ""
    }
  ]
}
"""

    return f"""{instruction}

ARTICLE:
\"\"\"
{article_text}
\"\"\"
"""
