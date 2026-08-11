import json


# =========================
# Extractors
# =========================

from extractors.text_extractor import extract_text

from extractors.contact_extractor import (
    extract_name,
    extract_email,
    extract_phone
)

from extractors.skills_extractor import extract_skills

from extractors.education_extractor import extract_education

from extractors.experience_extractor import extract_experience

from extractors.projects_extractor import extract_projects

from extractors.certifications_extractor import extract_certifications



# =========================
# ATS
# =========================

from ats.job_matcher import extract_job_skills

from ats.ats_score import calculate_ats_score



# =========================
# AI
# =========================

from ai.resume_analyzer import analyze_resume

from ai.interview_generator import generate_interview_questions

from ai.resume_score import calculate_resume_score





def parse_resume(pdf_path):


    # =========================
    # STEP 1
    # Extract PDF Text
    # =========================

    text = extract_text(pdf_path)



    # =========================
    # STEP 2
    # Resume Information
    # =========================

    skills = extract_skills(text)


    resume_data = {


        "name": extract_name(text),

        "email": extract_email(text),

        "phone": extract_phone(text),

        "skills": skills,

        "education": extract_education(text),

        "experience": extract_experience(text),

        "projects": extract_projects(text),

        "certifications": extract_certifications(text)

    }




    # =========================
    # STEP 3
    # ATS Score
    # =========================


    try:


        with open(
            "data/job_description.txt",
            "r",
            encoding="utf-8"
        ) as file:


            job_description = file.read()



        job_skills = extract_job_skills(
            job_description
        )



        ats_result = calculate_ats_score(

            skills,

            job_skills

        )


        resume_data["ats"] = ats_result



    except Exception as e:


        resume_data["ats"] = {


            "score":0,

            "matched_skills":[],

            "missing_skills":[],

            "error":str(e)

        }





    # =========================
    # STEP 4
    # AI Resume Analysis
    # =========================


    try:


        resume_data["analysis"] = analyze_resume(

            resume_data

        )


    except Exception as e:


        resume_data["analysis"] = {


            "strengths":[],

            "weaknesses":[],

            "suggestions":[],

            "error":str(e)

        }





    # =========================
    # STEP 5
    # Interview Questions
    # =========================


    try:


        resume_data["interview_questions"] = generate_interview_questions(

            resume_data

        )


    except Exception as e:


        resume_data["interview_questions"] = {


            "technical":[],

            "projects":[],

            "experience":[],

            "hr":[],

            "error":str(e)

        }





    # =========================
    # STEP 6
    # Resume Quality Score
    # =========================


    try:


        resume_data["resume_score"] = calculate_resume_score(

            resume_data

        )


    except Exception as e:


        resume_data["resume_score"] = 0





    return resume_data







# =========================
# TEST PARSER
# =========================


if __name__ == "__main__":


    resume = parse_resume(

        "resumes/sample_resume.pdf"

    )


    with open(

        "output/parsed_resume.json",

        "w",

        encoding="utf-8"

    ) as file:


        json.dump(

            resume,

            file,

            indent=4,

            ensure_ascii=False

        )



    print("Resume parsed successfully!")


    print("\nATS RESULT")

    print(resume["ats"])



    print("\nAI ANALYSIS")

    print(resume["analysis"])



    print("\nINTERVIEW QUESTIONS")

    print(resume["interview_questions"])



    print("\nRESUME SCORE")

    print(resume["resume_score"])