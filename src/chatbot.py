
from ai_assistant import get_ai_response


def career_chatbot(resume_context=""):
    """
    Interactive Career Guidance Chatbot.
    """

    print("\n===================================")
    print("   AI CAREER GUIDANCE CHATBOT")
    print("===================================")
    print("Ask questions about careers, skills,")
    print("interviews, learning paths, and resumes.")
    print("Type 'exit' to stop the chatbot.")
    print("-----------------------------------")

    while True:
        user_question = input("\nYou: ").strip()

        if user_question.lower() in ["exit", "quit", "bye"]:
            print("Chatbot: Thank you! Best wishes for your career.")
            break

        if not user_question:
            print("Chatbot: Please enter a question.")
            continue

        prompt = f"""
        You are an AI Career Guidance Assistant.

        Help the student with:
        - Career selection
        - Technical skills
        - Learning roadmaps
        - Resume preparation
        - Interview preparation
        - Job preparation

        Give simple, practical, student-friendly answers.

        Student Resume Context:
        {resume_context}

        Student Question:
        {user_question}
        """

        answer = get_ai_response(prompt)

        print("\nChatbot:", answer)
