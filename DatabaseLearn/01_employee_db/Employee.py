class Employee:
    def __init__(self, fname, lname, pay):
        self.fname = fname
        self.lname = lname
        self.pay = pay

    def email(self):
        return f"{self.fname.lower()}.{self.lname.lower()}@company.com"

    def fullname(self):
        return f"{self.fname} {self.lname}"

    def __repr__(self):
        return "Employee('{}','{}', {})".format(self.fname, self.lname, self.pay)