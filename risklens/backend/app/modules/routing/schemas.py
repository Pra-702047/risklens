from pydantic import BaseModel


class DepartmentOut(BaseModel):
    id: str
    name: str
    jurisdiction_type: str


class RoutingRuleCreate(BaseModel):
    category: str
    department_name: str
