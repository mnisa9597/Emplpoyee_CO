from fastapi import FastAPI
import uvicorn
import joblib
from pydantic import BaseModel


model = joblib.load('employee_log_model (1).pkl')
scaler = joblib.load('scaler_employee (1).pkl')

employee_app = FastAPI()


class EmployeeSchema(BaseModel):
    OverTime: str
    MonthlyIncome: int
    DistanceFromHome: int
    JobSatisfaction: int
    Age: int
    EnvironmentSatisfaction: int
    YearsAtCompany: int
    WorkLifeBalance: int
    Gender: str
    BusinessTravel: str
    JobRole: str


@employee_app.post('/predict', response_model=dict)
async def predict_employee(employee: EmployeeSchema):
    employee_data = employee.dict()



    time = employee_data.pop('OverTime')
    time_1_0 = [
        1 if time == 'Yes' else 0
    ]

    gen = employee_data.pop('Gender')
    gen_1_0 = [
        1 if gen == 'Female' else 0,
    ]

    business = employee_data.pop('BusinessTravel')
    business_1_0 = [
        1 if business == 'Travel_Rarely' else 0,
    ]

    role = employee_data.pop('JobRole')
    role_1_0 = [
        1 if role == 'Human Resources' else 0,
        1 if role == 'Laboratory Technician' else 0,
        1 if role == 'Manager' else 0,
        1 if role == 'Manufacturing Director' else 0,
        1 if role == 'Research Director' else 0,
        1 if role == 'Research Scientist' else 0,
        1 if role == 'Sales Executive' else 0,
        1 if role == 'Sales Representative' else 0,
    ]


    data = list(employee_data.values()) + time_1_0 + gen_1_0 + business_1_0 + role_1_0

    scaled_data = scaler.transform([data])
    pred = model.predict(scaled_data)[0]
    new_data = 'Yes' if pred == 1 else 'No'
    return {'Predict': new_data}

if __name__ == '__main__':
    uvicorn.run(employee_app, host='127.0.0.1', port=9009)
