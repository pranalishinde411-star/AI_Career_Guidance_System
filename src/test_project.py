
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from resume_parser import extract_resume_text
from nlp_preprocessing import preprocess_resume
from skill_extraction import extract_skills
from job_matching import analyze_job_description


class TestCareerGuidanceSystem(unittest.TestCase):

    def test_nlp_preprocessing(self):
        text = "Python and Machine Learning"
        result = preprocess_resume(text)

        self.assertIn("python", result)
        self.assertIn("machine", result)

    def test_skill_extraction(self):
        text = "I know Python, SQL, and Machine Learning."
        result = extract_skills(text)

        self.assertTrue(len(result) > 0)

    def test_job_matching(self):
        resume = "Python, Machine Learning, SQL"
        job_description = "Required skills: Python, SQL, Java."

        result = analyze_job_description(
            resume,
            job_description
        )

        self.assertIsNotNone(result)

    def test_resume_parser_function(self):
        self.assertTrue(callable(extract_resume_text))


if __name__ == "__main__":
    unittest.main(argv=["first-arg-is-ignored"], exit=False)
