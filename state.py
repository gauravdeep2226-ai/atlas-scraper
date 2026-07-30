from pydantic import BaseModel

class PermitRow(BaseModel):
    permit_id: str
    address: str
    permit_type: str
    description: str | None = None
    filed_date: str 
    issued_date: str | None = None
    value: float | None = None
    applicant: str | None = None
    applicant_address: str | None = None
    geolocalarea: str | None = None
    status: str | None = None 
    age_days: int | None = None
    freshness: str | None = None

class State(BaseModel):
    raw_data: str
    rows: list[PermitRow] = []
    errors: list[str] = []