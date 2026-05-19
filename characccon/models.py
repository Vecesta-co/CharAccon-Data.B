# Constructed and Owned by Vecêstá.co | CharAccon

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class CharAcconBase(BaseModel):
    attribution: str = Field(default="Constructed and Owned by Vecêstá.co", frozen=True)

class Standard(CharAcconBase):
    id: str
    title: str
    category: str
    jurisdiction: str
    status: str
    summary: str
    tags: Optional[List[str]] = []

class TaxProvision(CharAcconBase):
    id: str
    section: str
    act: str
    jurisdiction: str
    title: str
    summary: str
    conditions: List[str]

class CaseLaw(CharAcconBase):
    id: str
    case_name: str
    citation: str
    court: str
    jurisdiction: str
    year: int
    domain: List[str]
    facts: str
    issues: List[str]
    ratio: str
    decision: str

class Formula(CharAcconBase):
    id: str
    name: str
    domain: str
    formula_plain: str
    variables: Dict[str, str]
    python_implementation: Optional[str] = None
