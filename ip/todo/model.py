import datetime
def validate(date_text):
        try:
            datetime.date.fromisoformat(date_text)
        except ValueError:
            raise ValueError("Incorrect data format, should be YYYY-MM-DD")

class Task():
    def __init__(self,title,date ='2025-10-30', status = False):
        self.title = title
        self.due_date = validate(date)
        self.status = status

    def print_task(self):
        print(f"Task: {self.title} on date {self.due_date} status:{self.status}")

    def serialize(self):       
        r = self.title + ',' + self.due_date + ',' + str(self.status)
        return r
    
    @classmethod
    def from_serial(cls, one_line_data):
         d  = one_line_data.split(',')
         return cls(d[0],d[1],d[2])    
        
