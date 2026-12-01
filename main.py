import json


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

    def to_dict(self):
        return {"id":self.id,
                "title":self.title,
                "severity":self.severity,
                "status":self.status
                }
    
def save_incidents(incidents):
    x=[]
    for inc in incidents:
        x.append(inc.to_dict())
    with open('incidents.json', "w") as f:
        json.dump(x,f,indent=2)


def load_incidents():
    try:

        with open('incidents.json', 'r') as f:
            data = json.load(f)
    
        x = []
    
        for item in data:
            obj = Incident(
                item["id"],
                item["title"],
                item["severity"],
                item["status"]
            )
            x.append(obj)
    
        return x
    

    except FileNotFoundError:
        print("File not found")
        return []

    except json.JSONDecodeError:
        print("File corrupted")
        raise 

if __name__ == "__main__":
    try:
        incidents = load_incidents()

        print(f"Loaded {len(incidents)} incidents")

        for inc in incidents:
            print(inc)

    except json.JSONDecodeError:
        print("Unable to load incidents. Exiting program.")


    


