from .documents import DocumentRaw


class InvoiceLine:
    def __init__(self, net: float, vat_rate: float = 0.23) -> None:
        self.net = net
        self.vat_rate = vat_rate

    @property
    def gross(self) -> float:
        return round(self.net * (1 + self.vat_rate), 2)


line = InvoiceLine(net=1000.0)
print(line.gross)    # bez nawiasów, jak atrybut
line.net = 2000.0
print(line.gross)    # wartość przeliczona automatycznie