from pydantic import BaseModel, Field
from typing import Optional

class Education(BaseModel):
    university : str = Field(
        description="The name of the university or college of the candidate. Such as MIT, Harvard, Stanford etc."
    )

    degree : str = Field(
        description="The name of the degree of the candidate. Such as B.E., B.Sc, BBA etc."
    )


class Experience(BaseModel):
    company : str = Field(
        description="The name of the company where the candidate has worked. Such as Google, Microsoft, Amazon etc."
    )

    designation : str = Field(
        description="The designation of the candidate in the company. Such as Software Engineer, Data Scientist, Product Manager etc."
    )

class Skills(BaseModel):
    skills : str = Field(
        description="The skills of the candidate. Such as Python, Java, SQL, Machine Learning etc."
    )

class Projects(BaseModel):
    project_name : str = Field(
        description="The name of the project done by the candidate. Such as Resume Parser, Chatbot, E-commerce Website etc."
    )

    project_description : str = Field(
        description="The description of the project done by the candidate. Such as Resume Parser is a tool that extracts information from resumes and converts it into structured data."
    )

class Achievements(BaseModel):
    achievement : Optional[str] = Field(
        description="The achievements of the candidate. Such as Winner of Hackathon, Published Research Paper, Certified AWS Solutions Architect etc."
    )

class Resume(BaseModel):
    name : str = Field(
        description="The name of the candidate. Such as John Doe, Jane Smith etc."
    )

    email : str = Field(
        description="The email of the candidate. Such as john.doe@example.com, jane.smith@example.com etc."
    )

    education : list[Education]
    experience : list[Experience]
    skills : list[Skills]
    projects : list[Projects]
    achievements : list[Achievements]