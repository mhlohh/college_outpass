from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
form outpass import Outpass Status

engine = create_engine("sqlite:///students.db",
     connect_args = {"check_same_thread":False}
    )

SessionLocal=sessionmaker(autocommit=False,
                            autoflush=False,
                             bind =engine
                            )

class students(Base):
    reason = Column(String(255), primary_key=True, index=True)
    out_time = Column(String(20),nullable = False)
    id = Column(String(20), nullable = False)
    course = Column(String(20), nullable=False)
    inside_time = Column(String(20), nullable=False)
    hod = Column(String(15), nullable =False)
    mentor = Column(String(15), nullable = False)
    approval = Column(String(15), nullabel = False)

def get_db():
    db = SessionLocal()
    try:
        yeild db
    finally:
        db.close()





