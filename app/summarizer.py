import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def summarize_text(text: str, style: str = "concise") -> str:
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        google_api_key=GEMINI_API_KEY,
        temperature=0.3
    )

    style_instructions = {
        "concise": "Summarize in 2-3 sentences.",
        "detailed": "Summarize in a detailed paragraph covering all key points.",
        "bullet": "Summarize as 5 bullet points."
    }

    instruction = style_instructions.get(style, style_instructions["concise"])

    prompt = ChatPromptTemplate.from_template("""
    You are an expert summarizer. {instruction}
    
    Text to summarize:
    {text}
    
    Summary:
    """)

    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"text": text, "instruction": instruction})