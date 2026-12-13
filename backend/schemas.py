from pydantic import BaseModel

class StudentData(BaseModel):
    Hours_Studied: int
    Attendance: int
    Sleep_Hours: int
    Previous_Scores: int
    Tutoring_Sessions: int
    Physical_Activity: int

    Parental_Involvement: str
    Access_to_Resources: str
    Motivation_Level: str
    Family_Income: str
    Teacher_Quality: str
    Peer_Influence: str
    Parental_Education_Level: str
    Distance_from_Home: str

    Extracurricular_Activities: str
    Internet_Access: str
    School_Type: str
    Learning_Disabilities: str
    Gender: str

class PredictionResponse (BaseModel):
    predicted_exam_score : float