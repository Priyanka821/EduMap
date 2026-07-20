"""
LangChain + Gemini integration layer.
Centralizes prompt templates and LLM calls so routes stay thin.
"""
from typing import List, Optional

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

from config import settings

_llm: Optional[ChatGoogleGenerativeAI] = None


def get_llm() -> ChatGoogleGenerativeAI:
    """Lazily instantiate a single shared LLM client."""
    global _llm
    if _llm is None:
        _llm = ChatGoogleGenerativeAI(
            model=settings.GEMINI_MODEL,
            google_api_key=settings.GOOGLE_API_KEY,
            temperature=0.7,
        )
    return _llm


ROADMAP_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are an expert educational and career advisor. Generate a clear, "
            "actionable, step-by-step educational roadmap tailored to the student's "
            "profile. Structure it with phases/milestones, recommended resources, "
            "estimated timelines, and skills to acquire at each stage. Use Markdown "
            "with headings and bullet points.",
        ),
        (
            "human",
            "Student profile:\n"
            "Education level: {education_level}\n"
            "Field of interest: {field_of_interest}\n"
            "Career goal: {career_goal}\n"
            "Skills: {skills}\n"
            "Strengths: {strengths}\n"
            "Weaknesses: {weaknesses}\n"
            "Preferred learning style: {learning_style}\n"
            "Time commitment: {time_commitment} hours/week\n"
            "Additional notes: {additional_notes}\n\n"
            "Generate a personalized educational roadmap.",
        ),
    ]
)


_nvidia_client = None

def get_nvidia_client():
    global _nvidia_client
    if _nvidia_client is None:
        import openai
        _nvidia_client = openai.OpenAI(
            api_key=settings.NVIDIA_API_KEY,
            base_url="https://integrate.api.nvidia.com/v1"
        )
    return _nvidia_client


def generate_roadmap(profile: dict, additional_notes: str = "") -> str:
    """Generate a personalized roadmap string using Gemini or Nvidia."""
    if settings.NVIDIA_API_KEY:
        client = get_nvidia_client()
        system_content = (
            "You are an expert educational and career advisor. Generate a clear, "
            "actionable, step-by-step educational roadmap tailored to the student's "
            "profile. Structure it with phases/milestones, recommended resources, "
            "estimated timelines, and skills to acquire at each stage. Use Markdown "
            "with headings and bullet points."
        )
        human_content = (
            f"Student profile:\n"
            f"Education level: {profile.get('education_level', 'N/A')}\n"
            f"Field of interest: {profile.get('field_of_interest', 'N/A')}\n"
            f"Career goal: {profile.get('career_goal', 'N/A')}\n"
            f"Skills: {', '.join(profile.get('skills', [])) or 'N/A'}\n"
            f"Strengths: {profile.get('strengths') or 'N/A'}\n"
            f"Weaknesses: {profile.get('weaknesses') or 'N/A'}\n"
            f"Preferred learning style: {profile.get('preferred_learning_style') or 'N/A'}\n"
            f"Time commitment: {profile.get('time_commitment_hours_per_week') or 'N/A'} hours/week\n"
            f"Additional notes: {additional_notes or 'None'}\n\n"
            f"Generate a personalized educational roadmap."
        )
        response = client.chat.completions.create(
            model=settings.NVIDIA_MODEL,
            messages=[
                {"role": "system", "content": system_content},
                {"role": "user", "content": human_content}
            ],
            temperature=0.7
        )
        return response.choices[0].message.content

    llm = get_llm()
    chain = ROADMAP_PROMPT | llm
    response = chain.invoke(
        {
            "education_level": profile.get("education_level", "N/A"),
            "field_of_interest": profile.get("field_of_interest", "N/A"),
            "career_goal": profile.get("career_goal", "N/A"),
            "skills": ", ".join(profile.get("skills", [])) or "N/A",
            "strengths": profile.get("strengths") or "N/A",
            "weaknesses": profile.get("weaknesses") or "N/A",
            "learning_style": profile.get("preferred_learning_style") or "N/A",
            "time_commitment": profile.get("time_commitment_hours_per_week") or "N/A",
            "additional_notes": additional_notes or "None",
        }
    )
    return response.content


CHATBOT_SYSTEM_PROMPT = (
    "You are EDUMap's AI assistant. You help students with educational and "
    "career-related questions. Use the student's profile, their generated "
    "roadmap, and any uploaded document context provided below to give "
    "specific, personalized, and encouraging answers. If context is missing, "
    "answer using general best knowledge but stay on educational/career topics."
)


def build_chat_context(profile: Optional[dict], roadmap: Optional[str], document_context: Optional[str]) -> str:
    parts = []
    if profile:
        parts.append(f"Student profile: {profile}")
    if roadmap:
        parts.append(f"Generated roadmap:\n{roadmap}")
    if document_context:
        parts.append(f"Relevant uploaded document content:\n{document_context}")
    return "\n\n".join(parts) if parts else "No additional context available."


def chat_with_bot(
    user_message: str,
    history: List[dict],
    profile: Optional[dict] = None,
    roadmap: Optional[str] = None,
    document_context: Optional[str] = None,
) -> str:
    """
    Send a message to Gemini with conversation memory and contextual grounding
    (profile + roadmap + document excerpts).
    """
    llm = get_llm()
    context = build_chat_context(profile, roadmap, document_context)

    messages = [SystemMessage(content=f"{CHATBOT_SYSTEM_PROMPT}\n\nContext:\n{context}")]

    for turn in history:
        if turn["role"] == "user":
            messages.append(HumanMessage(content=turn["content"]))
        else:
            messages.append(AIMessage(content=turn["content"]))

    messages.append(HumanMessage(content=user_message))

    response = llm.invoke(messages)
    return response.content
