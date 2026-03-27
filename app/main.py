from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.database import engine, SessionLocal
from app.models import EmployeeDB

app = FastAPI()


EmployeeDB.metadata.create_all(bind=engine)



class Employee(BaseModel):
    full_name: str
    job_title: str
    country: str
    salary: float



@app.post("/employees")
def create_employee(emp: Employee):
    db = SessionLocal()

    db_emp = EmployeeDB(**emp.model_dump())
    db.add(db_emp)
    db.commit()
    db.refresh(db_emp)

    db.close()
    return db_emp



@app.get("/employees")
def get_employees():
    db = SessionLocal()
    employees = db.query(EmployeeDB).all()
    db.close()
    return employees



@app.get("/salary/{emp_id}")
def calculate_salary(emp_id: int):
    db = SessionLocal()
    emp = db.query(EmployeeDB).filter(EmployeeDB.id == emp_id).first()
    db.close()

    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")

    gross = emp.salary

    if emp.country == "India":
        deduction = gross * 0.10
    elif emp.country == "United States":
        deduction = gross * 0.12
    else:
        deduction = 0

    return {
        "gross_salary": gross,
        "net_salary": gross - deduction,
        "deduction": deduction
    }



@app.get("/salary/metrics")
def salary_metrics():
    db = SessionLocal()
    employees = db.query(EmployeeDB).all()
    db.close()

    if not employees:
        return {
            "min_salary": 0,
            "max_salary": 0,
            "avg_salary": 0
        }

    salaries = [emp.salary for emp in employees]

    return {
        "min_salary": min(salaries),
        "max_salary": max(salaries),
        "avg_salary": sum(salaries) / len(salaries)
    }