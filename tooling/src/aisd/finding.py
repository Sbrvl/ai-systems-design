from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class Finding:
    """One problem found by a check. Field order makes sorting group findings by check."""

    check: str
    path: str
    line: int
    message: str

    def __str__(self) -> str:
        return f"{self.path}:{self.line}: [{self.check}] {self.message}"
