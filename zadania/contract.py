from dataclasses import dataclass, field


@dataclass
class Contract:
    doc_id: str
    party: str
    value: float = 0.0
    tags: list[str] = field(default_factory=list)


a = Contract("UM-1", "Kancelaria Nowak", 3500.0)
b = Contract("UM-1", "Kancelaria Nowak", 3500.0)
a.tags.append("prawo")
print(a)
print(a == b, b.tags)