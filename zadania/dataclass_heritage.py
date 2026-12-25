from dataclasses import dataclass, field


try:
    @dataclass
    class Base:
        doc_id: str
        tags: list[str] = field(default_factory=list)

    @dataclass
    class Invoice(Base):
        amount: float
except TypeError as err:
    print(f"TypeError: {err}")


@dataclass(kw_only=True)
class Base2:
    doc_id: str
    tags: list[str] = field(default_factory=list)


@dataclass(kw_only=True)
class Invoice2(Base2):
    amount: float

print(Invoice2(doc_id="FV-1", amount=99.0))
