from dotenv import load_dotenv

load_dotenv()

import base64
import streamlit as st
import os
import io
import pdf2image
import google.generativeai as genai


genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))


def get_gemini_response(input, pdf_content, prompt):

    model = genai.GenerativeModel("gemini-2.5-flash")

    response = model.generate_content(
        [input, *pdf_content, prompt]
    )

    return response.text


def input_pdf_setup(uploaded_file):

    if uploaded_file is not None:

        ## Convert the PDF to images
        images = pdf2image.convert_from_bytes(
            uploaded_file.read(),
            poppler_path=r"C:\Users\sh\Downloads\Release-26.02.0-0\poppler-26.02.0\Library\bin"
        )

        pdf_parts = []

        ## Convert every page to image
        for page in images:

            # Convert to bytes
            img_byte_arr = io.BytesIO()

            page.save(
                img_byte_arr,
                format="JPEG"
            )

            img_byte_arr = img_byte_arr.getvalue()

            pdf_parts.append(
                {
                    "mime_type": "image/jpeg",
                    "data": base64.b64encode(
                        img_byte_arr
                    ).decode()
                }
            )

        return pdf_parts

    else:
        raise FileNotFoundError("No file uploaded")


## Streamlit App

st.set_page_config(
    page_title="ATS Resume Expert"
)

st.header("ATS Tracking System")

input_text = st.text_area(
    "Job Description: ",
    key="input"
)

uploaded_file = st.file_uploader(
    "Upload your resume (PDF)...",
    type=["pdf"]
)


if uploaded_file is not None:
    st.write("PDF Uploaded Successfully")


submit_1 = st.button("Please Tell Me About the Resume")

submit_3 = st.button("Percentage Match")


input_prompt1 = """
You are an experienced Technical Recruiter and Human Resources Manager
specializing in hiring candidates for Artificial Intelligence, Machine
Learning, Data Science, and Software Engineering roles.

Your task is to carefully analyze the candidate's resume against the
provided job description.

Evaluate the candidate based ONLY on the information available in the
resume and the job description. Do not assume that the candidate has a
skill, experience, certification, or qualification that is not explicitly
mentioned in the resume.

Provide your analysis using the following structure:

1. Overall Evaluation
- Give a concise assessment of how well the candidate's profile fits the role.

2. Matching Skills
- Identify the technical skills, programming languages, frameworks,
  libraries, tools, and technologies in the resume that match the job description.

3. Relevant Experience
- Identify relevant work experience, internships, projects, education,
  and certifications related to the position.

4. Strengths
- Explain the strongest aspects of the candidate's profile for this role.

5. Weaknesses or Gaps
- Identify important requirements from the job description that are missing
  or insufficiently demonstrated in the resume.

6. Recommendations
- Suggest specific improvements the candidate could make to the resume
  to better match the job description.

7. Hiring Assessment
- Give one final assessment:
  Strong Match, Good Match, Moderate Match, or Weak Match.

Keep the evaluation professional, objective, evidence-based, and concise.
"""


input_prompt3 = """
You are an expert Applicant Tracking System (ATS) analyzer and technical
recruiter specializing in Artificial Intelligence, Machine Learning,
Data Science, and Software Engineering positions.

Your task is to compare the candidate's resume with the provided job
description and determine how closely the resume matches the requirements
of the position.

Analyze ALL pages of the resume carefully.

Evaluate the following areas:

- Required technical skills
- Programming languages
- Machine Learning and Deep Learning technologies
- Frameworks and libraries
- Tools and platforms
- Relevant work experience
- Projects
- Education
- Certifications
- Job-specific keywords
- Responsibilities mentioned in the job description

Do not invent or assume information that is not present in the resume.

Provide the result using exactly this structure:

1. ATS MATCH SCORE
Give an estimated match percentage from 0% to 100%.

2. MATCHING KEYWORDS
List the important keywords and skills from the job description that
are already present in the resume.

3. MISSING KEYWORDS
List the important keywords, skills, technologies, or requirements from
the job description that are missing from the resume.

4. SKILL MATCH ANALYSIS
Explain which required skills are strongly matched, partially matched,
or not matched.

5. EXPERIENCE MATCH
Explain how well the candidate's experience and projects correspond
to the responsibilities of the position.

6. RESUME GAPS
Identify the most important weaknesses or missing information that may
reduce the ATS match.

7. IMPROVEMENT RECOMMENDATIONS
Provide specific and practical recommendations for improving the resume
for this particular job description.

8. FINAL VERDICT
Give one final conclusion:
Strong Match, Good Match, Moderate Match, or Weak Match.

Important:
- Analyze the entire resume, including multiple pages.
- Do not reward a keyword simply because it appears in an unrelated context.
- Do not invent experience or skills.
- Focus on relevance to the specific job description.
- Keep the analysis professional and evidence-based.
"""


if submit_1:

    if uploaded_file is not None:

        pdf_content = input_pdf_setup(uploaded_file)

        response = get_gemini_response(
            input_prompt1,
            pdf_content,
            input_text
        )

        st.subheader("The Response is")

        st.write(response)

    else:

        st.write("Please upload the resume")


elif submit_3:

    if uploaded_file is not None:

        pdf_content = input_pdf_setup(uploaded_file)

        response = get_gemini_response(
            input_prompt3,
            pdf_content,
            input_text
        )

        st.subheader("The Response is")

        st.write(response)

    else:

        st.write("Please upload the resume")