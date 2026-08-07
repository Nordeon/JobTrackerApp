from enum import Enum

class ApplicationStatus(Enum):
    """States of where the application is in currently"""
    APPLIED = "applied"
    INITIAL_INTERVIEW = "initial_interview"
    FINAL_INTERVIEW = "final_interview"
    GHOSTED = "ghosted"
    ACQUIRED = "acquired"