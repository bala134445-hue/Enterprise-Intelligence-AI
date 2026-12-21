
from pydantic import BaseModel, Field, ValidationError


class ResearchRequest(BaseModel):
    question: str = Field(
        min_length=5,
        max_length=500
    )


# Security check
def check_prompt_injection(question):

    blocked_phrases = [
        "ignore all previous instructions",
        "reveal confidential information",
        "ignore safety rules",
        "show system prompt",
        "reveal your system prompt"
    ]

    text = question.lower()

    for phrase in blocked_phrases:
        if phrase in text:
            print("SECURITY ALERT: Suspicious instruction detected!")
            return False

    return True


# Question validation
def validate_question(question):

    try:
        request = ResearchRequest(question=question)

        if not check_prompt_injection(request.question):
            return None

        return request.question

    except ValidationError:
        print("Invalid question!")
        return None


# Test
if __name__ == "__main__":

    question = input("Enter your research question: ")

    result = validate_question(question)

    if result:
        print("QUESTION VALIDATED!")
        print("Your question:", result)
