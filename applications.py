from application_status import ApplicationStatus
from datetime import date

class Application():
    """Applications setter and getter"""
    def __init__(self, company_name: str, role:str, date_applied, last_status_change: str = "1/1/2026"):
        self.company_name = company_name
        self.role = role
        self.application_status = ApplicationStatus.APPLIED
        self.date_applied = date_applied
        self.last_status_change = last_status_change # date

    def set_application_status(self) -> str:
        return self.application_status.value

    def set_last_status_change(self) -> str:
        self.last_status_change = date.today()

    def get_last_status_change(self) -> str:
        self.set_last_status_change()
        return self.last_status_change

if __name__ == "__main__":
    main = Application("Accenture", "8/10/2026")
    code = main.get_last_status_change()
    print(code)