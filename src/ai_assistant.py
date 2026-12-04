
import os
from openai import OpenAI
from google.colab import userdata


def get_ai_response(prompt, resume_context=""):
    try:
        api_key = userdata.get("OPENAI_API_KEY")
        client = OpenAI(api_key=api_key)

        response = client.responses.create(
            model="gpt-5.5",
            input=prompt
        )

        return response.output_text

    except Exception as e:
        return f"AI service unavailable: {e}"


def generate_professional_summary(resume_text):
    prompt = f"Create a professional resume summary based on these details:\n{resume_text}"
    return get_ai_response(prompt)


def improve_project_description(project_text):
    prompt = f"Improve this project description for a resume:\n{project_text}"
    return get_ai_response(prompt)


def create_learning_roadmap(resume_text, target_role):
    prompt = f"Create a 12-week learning roadmap for {target_role} based on this resume:\n{resume_text}"
    return get_ai_response(prompt)


def suggest_resume_improvements(resume_text):
    prompt = f"Suggest improvements for this resume:\n{resume_text}"
    return get_ai_response(prompt)
