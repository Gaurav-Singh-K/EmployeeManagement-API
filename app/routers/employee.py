from fastapi import APIRouter

router = APIRouter(
    prefix="/employees",
    tags=['Employees']
)

@router.get("/")
def get_employees():
    return {'msg' : 'Returned all the emplyoees'}

@router.get("/{id}")
def get_employee(id : int):
    return {"emp info" : id}

@router.post("/")
def create_employees():
    return {'msg' : 'employees created successfully'}
