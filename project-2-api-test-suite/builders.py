import random

class UserDataBuilder:
    def __init__(self):
        self.data = {
            "name" : f"TestUser{random.randint(1000 , 9999)}" ,
            "job" : "SDET"
        }

    def with_name(self, name):
        self.data["name"] = name
        return self

    def with_job(self, job):
        self.data["job"] = job
        return self

    def with_missing_job(self):
        del self.data["job"]
    
    def build(self):
        return self.data