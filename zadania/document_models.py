from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import date


@dataclass
class Document(ABC):
    doc_id: str
    content: str
    tags: list[str] = field(default_factory=list)
    
    @abstractmethod
    def summary(self) -> str: ...


@dataclass
class Invoice(Document):
    amount: float = 0.0
    due_date: date | None = None

    def is_overdue(self, today: date) -> bool:
        return self.due_date is not None and self.due_date < today

    def summary(self) -> str:
        return f"Invoice {self.doc_id}: {self.amount:.2f} PLN"

invoice = Invoice(doc_id="FV-7", content="...", amount=1200.0, due_date=date(2026, 1, 31))
print(invoice.summary(), invoice.is_overdue(today=date(2026, 2, 1)))

try:
    Document(doc_id="DOC-1", content="...")
except TypeError as err:
    print(f"TypeError: {err}")

print(invoice)