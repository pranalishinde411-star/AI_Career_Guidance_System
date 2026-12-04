
import os
import sys

# Add source directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from resume_parser import parse_resume
from nlp_preprocessing import preprocess_resume
from skill_extraction import extract_skills
from career_recommendation import recommend_careers
from job_matching import analyze_job_description, generate_skill_gap_report
from ai_assistant import (
    generate_professional_summary,
    improve_project_description,
    create_learning_roadmap,
    suggest_resume_improvements
)
from chatbot import career_chatbot


def main():

    print("\n==============================================")
    print(" AI-POWERED CAREER GUIDANCE AND RESUME SYSTEM")
    print("==============================================")

    resume_path = input("\nEnter resume PDF path: ").strip()

    if not os.path.exists(resume_path):
        print("Error: Resume file not found.")
        return

    print("\nParsing resume...")

    resume_data = parse_resume(resume_path)
    resume_text = resume_data.get("full_text", "")

    if not resume_text:
        print("No text found in the resume.")
        return

    print("\nResume parsed successfully!")

    # NLP preprocessing
    processed_text = preprocess_resume(resume_text)

    print("\nNLP preprocessing completed.")

    # Skill extraction
    extracted_skills = extract_skills(resume_text)

    print("\n========== EXTRACTED SKILLS ==========")
    print(extracted_skills)

    # Career recommendations
    model_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "models",
        "career_recommendation_model.pkl"
    )

    print("\n========== CAREER RECOMMENDATIONS ==========")

    if os.path.exists(model_path):
        recommendations = recommend_careers(
            resume_text,
            model_path,
            top_n=5
        )

        print(recommendations)
    else:
        print("Career recommendation model not found.")
        print("Please train the career recommendation model first.")

    # Main menu
    while True:

        print("\n==============================================")
        print("                 MAIN MENU")
        print("==============================================")
        print("1. Analyze Job Description")
        print("2. Generate Professional Summary")
        print("3. Improve Project Description")
        print("4. Generate Learning Roadmap")
        print("5. Suggest Resume Improvements")
        print("6. Start Career Guidance Chatbot")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ").strip()

        if choice == "1":

            job_description = input(
                "\nPaste the Job Description:\n"
            ).strip()

            result = analyze_job_description(
                resume_text,
                job_description
            )

            report = generate_skill_gap_report(result)

            print("\n========== JOB MATCHING REPORT ==========")
            print(report)

        elif choice == "2":

            print("\nGenerating professional summary...")
            print(generate_professional_summary(resume_text))

        elif choice == "3":

            project_text = input(
                "\nEnter your project description:\n"
            ).strip()

            print("\nImproved Project Description:")
            print(improve_project_description(project_text))

        elif choice == "4":

            target_role = input(
                "\nEnter your target career role:\n"
            ).strip()

            print("\nLearning Roadmap:")
            print(create_learning_roadmap(resume_text, target_role))

        elif choice == "5":

            print("\nResume Improvement Suggestions:")
            print(suggest_resume_improvements(resume_text))

        elif choice == "6":

            career_chatbot(resume_text)

        elif choice == "7":

            print("\nThank you for using the Career Guidance System!")
            break

        else:

            print("Invalid choice. Please select between 1 and 7.")


if __name__ == "__main__":
    main()
