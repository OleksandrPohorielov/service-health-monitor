from dataclasses import dataclass, field

@dataclass
class CheckResult:
    name: str
    success: bool
    message: str
    details: dict = field(default_factory=dict)
