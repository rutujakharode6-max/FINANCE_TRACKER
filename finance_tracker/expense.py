import uuid
import datetime
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any

class ValidationError(Exception): pass

@dataclass
class Expense:
    date: str
    amount: float
    category: str
    description: str = ""
    payment_method: Optional[str] = None
    tags: List[str] = field(default_factory=list)
    recurring: bool = False
    recurrence_rule: Optional[str] = None
    id: str = field(default_factory=lambda: str(uuid.uuid4()))

    def __post_init__(self):
        try:
            datetime.date.fromisoformat(str(self.date))
        except (ValueError, TypeError):
            raise ValidationError(f"Invalid date format: {self.date}")
        
        try:
            self.amount = float(self.amount)
            if self.amount <= 0: raise ValueError
        except (ValueError, TypeError):
            raise ValidationError(f"Amount must be a positive number. Got: {self.amount}")
        
        if not self.category or not str(self.category).strip():
            raise ValidationError("Category cannot be empty.")
        self.category = str(self.category).strip().title()
        
        if self.description is None: self.description = ""
        else:
            self.description = str(self.description)
            if len(self.description) > 200: raise ValidationError("Description too long.")
        
        if self.tags is None: self.tags = []
        elif not isinstance(self.tags, list): self.tags = list(self.tags)
        self.tags = [str(tag) for tag in self.tags]

    def to_dict(self) -> Dict[str, Any]:
        return {"id": self.id, "date": self.date, "amount": self.amount, "category": self.category,
                "description": self.description, "payment_method": self.payment_method,
                "tags": self.tags, "recurring": self.recurring, "recurrence_rule": self.recurrence_rule}

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Expense': return cls(**data)
