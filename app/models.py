from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class EmployeeDB(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String)
    job_title = Column(String)
    country = Column(String)
    salary = Column(Float)