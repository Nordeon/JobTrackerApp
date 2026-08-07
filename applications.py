from abc import ABC, abstractmethod
from application_status import ApplicationStatus
class Applications():
    """Applications container"""
    def __init__(self, company_name: str, date_applied, last_date_applied):
        self.company_name = company_name
        self.application_status = ApplicationStatus.APPLIED
        self.date_applied = date_applied
        self.last_date_applied = last_date_applied

    def change_application_status(self) -> str:
        return self.application_status.value