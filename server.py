from fastmcp import FastMCP

from data import employees
app = FastMCP("My employee server")


@app.tool
def list_employees():
     """ Retreive list of all the employess"""
     return employees

@app.tool
def get_employee(employee_id: int) -> dict:
    """Retrieve employee details by unique employee ID."""

    if employee_id <= 0:
        return {"error": "Employee ID must be positive"}

    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    return {"error": f"Employee ID {employee_id} not found"}


@app.tool
def get_employees_by_department(
    department: str
) -> list[dict] | dict:
    """Retrieve all employees working in a specified department."""

    result = [
        employee for employee in employees
        if employee["department"].lower()
        == department.strip().lower()
    ]

    if not result:
        return {"error": f"Department '{department}' not found"}

    return result


@app.tool
def list_departments() -> list[str]:
    """Retrieve a list of all unique employee departments."""

    return sorted({
        employee["department"]
        for employee in employees
    })


if __name__ == "__main__":
    app.run(
        transport="http",
        host="127.0.0.1",
        port=8000
    )

