from fastapi import FastAPI
from datetime import datetime
from outpass import Outpass, Status
app = FastAPI()



list = {
    "24AM012":Outpass(
       reason="Going out for cycling",
       out_time = datetime(2026, 12, 15, 14, 30, 0),
       id="24AM012",
       course="Btech",
       inside_time=datetime(2026, 12, 15, 14, 30, 0),
       hod = Status.APPROVED,
       mentor = Status.PENDING,
       approval = Status.PENDING,
    )
    } 

@app.get("/")
async def root():
    return list


