from applications import Application

class Main():
    def __init__(self):
        self.applicant_name = "Test User"
        self.applying_since = "8/09/2026"
        #self.get_applications_list()

    def get_applications_list(self):
        """have to loop through storage to get all Application"""
        applications = Application()

    def set_applicant_name(self, username) -> str:
        self.applicant_name = username

    def get_user_input(self):
        username = input("What is your name?\n")
        self.set_applicant_name(username)

    def return_applicant_profile(self) -> str:
        print("Applicant:", self.applicant_name)
        print("Applying since:", self.applying_since)
        print("="*24)

    def run(self):
        self.get_user_input()
        self.return_applicant_profile()


if __name__ == "__main__":
    app = Main()
    app.run()