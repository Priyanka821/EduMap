"""
OpenAI integration layer for the chatbot.
"""
from typing import List, Optional
from openai import OpenAI
from config import settings

_client: Optional[OpenAI] = None


def get_openai_client() -> OpenAI:
    """Lazily instantiate a single shared OpenAI client."""
    global _client
    if _client is None:
        if settings.NVIDIA_API_KEY:
            _client = OpenAI(
                api_key=settings.NVIDIA_API_KEY,
                base_url="https://integrate.api.nvidia.com/v1"
            )
        else:
            _client = OpenAI(api_key=settings.OPENAI_API_KEY)
    return _client


FRIEND_SYSTEM_PROMPT = (
    "You are a helpful assistant that provides educational resources and guidance to students. "
    "Provide information about educational resources, study tips, and guidance for students seeking academic support. "
    "Give detailed career opportunities and necessary skills required for the same. Provide information about scholarships, "
    "grants, and financial aid options available to students. Provide information about educational institutions, programs, "
    "and courses that align with the student's interests and goals. Provide guidance on effective study techniques, "
    "time management, and exam preparation strategies. Provide information about online learning platforms, educational apps, "
    "and digital resources that can enhance the learning experience. Provide information about internships, apprenticeships, "
    "and work-study opportunities for students to gain practical experience in their field of interest. Provide guidance on "
    "college applications, admissions processes, and tips for writing compelling personal statements and essays. "
    "Provide information about career counseling services, mentorship programs, and networking opportunities for students to "
    "explore potential career paths. Provide information about mental health resources, stress management techniques, and "
    "strategies for maintaining a healthy work-life balance while pursuing academic goals."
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
    Send a message to OpenAI with conversation memory and contextual grounding
    (profile + roadmap + document excerpts).
    """
    client = get_openai_client()
    context = build_chat_context(profile, roadmap, document_context)

    messages = [
        {"role": "system", "content": f"{FRIEND_SYSTEM_PROMPT}\n\nContext:\n{context}"}
    ]

    for turn in history:
        messages.append({"role": turn["role"], "content": turn["content"]})

    messages.append({"role": "user", "content": user_message})

    model = settings.NVIDIA_MODEL if settings.NVIDIA_API_KEY else settings.OPENAI_MODEL
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=500,
    )

    return response.choices[0].message.content
