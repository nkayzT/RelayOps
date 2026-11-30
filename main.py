class Incident:
    def __init__(self,id,title,severity,status="open"):
        self.id=id
        self.title=title
        self.severity=severity
        self.status=status

    def __repr__(self):
        return f"{self.id , self.title,self.severity,self.status}"
    
    def close(self):
        self.status="closed"

    def __eq__(self,other):
        return self.id==other.id


