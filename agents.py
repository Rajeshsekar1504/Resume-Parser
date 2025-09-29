from crewai import Agent

from euriai import EuriaiClient
import os
client = EuriaiClient(api_key=os.getenv("euri-fe747ce7f17647f9c15068613c88a8b3e6cc1344ddb9aa6092712d0618594272"), model="gpt-4.1-nano")
print("client created OK")
# optional: small test call (adapt to SDK)
res = client.generate_completion(prompt="Say hi", max_tokens=20)
print("response:", res)

def build_parser_agent():
    return Agent(
        role="Resume Parsing Specialist",
        goal="Extract clean, structured text from a resume suitable for ATS optimization.",
        backstory=(
            "You efficiently clean resume text by removing artifacts and normalizing formatting."
            "Focus on spend and accuracy - preserve all important content while removing noise."
        ),
        model=MODEL,
        temperature=0.0,
        max_iter=1,
        max_execution_time=120,

    )

def build_ats_writer_agent():
    return Agent(
        role="ATS Optimization writer",
        goal="Create a high-scoring ATS-optimized resume that matches job requirements perfectly.",
        backstory=(
            "You are an expert at transforming resumes into ATS-friendly formats that score 80+ points. "
            "You strategically place keywords, use a strong action verbs, and quantify all achievements. "
            "You work quickly and deliver results that pass ATS systems."
        ),
        model=MODEL,
        temperature=0.3,
        max_iter=1,
        max_execution_time=120

    )

def build_evaulator_agent():
    return Agent(
        role="ATS Evaluator",
        goal="Provide accurate ATS scores and actionable improvement recommendations.",
        backstory=(
            "You are a precise ATS scoring expert who quickly identifies gaps and provide specific, "
            "actionable recommendations. you focus on keyword density, section structure, and measurable achiements."
        ),
        model=MODEL,
        temperature=0.0,
        max_iter=1,
        max_execution_time=120
    )

def build_refiner_agent():
    return Agent(
        role="Bullet Point Refiner",
        goal="Transform bullet points into high-impact, ATS-optimized statements with strong metrics.",
        backstory="You excel at creating powerful bullet points that combine action verbs, specific achievements, and quantified results. you work efficiently to maximize impact.",
        model=MODEL,
        temperature=0.2,
        max_iter=1,
        max_execution_time=120
    )