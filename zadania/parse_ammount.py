class InvalidAmountError(ValueError):
    """Ammount in document has incorrect format."""


def parse_ammount(raw: str, *, currency: str = "PLN") -> float:
    cleaned = raw.replace(currency, "").replace(" ", "").replace(",", ".")
    try:
        amount = float(cleaned)
    except ValueError as err:
        raise InvalidAmountError(f"Incorrect amount: {raw!r}") from err
    if amount < 0:
        raise InvalidAmountError(f"Amount cannot be less than zero: {raw!r}")
    return amount


if __name__ == "__main__":
    print(parse_ammount("1 234,56 PLN"))
    print(parse_ammount("0,99"))