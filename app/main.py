from fastapi import FastAPI, HTTPException, status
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

@app.get("/outpass")
def get_all_outpass():
    return list

@app.get("/outpass/{id}")
def get_outpass(id:str) -> Outpass:
    if id not in list:
        raise HTTPException(
            status_code=HTTP_404_NOT_FOUND,
            detail=f"Outpass with ID {id} not found",
        )
    else:
        return list[id] 

@app.post("/outpass")
def create_outpass(outpass: Outpass):
    if outpass.id in list:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Outpass id:{outpass.id} already exist"
            )
    else:
        print("SUCESS: new outpass")
        list[outpass.id]=outpass

@app.put("/outpass")
def update_outpass(outpass: Outpass):
    if outpass.id not in list:
        raise HTTPException(
            status=status.HTTP_404_NOT_FOUND,
            detail=f"Outpass with {outpass.id} not found!"
        )
    else:
        list[outpass.id] = outpass

@app.delete("/outpass/{id}")
def delete_outpass(id:str):
    if id not in list:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Outpass with id:{id} not found"
            )
    else:
        list.pop(id,None)
