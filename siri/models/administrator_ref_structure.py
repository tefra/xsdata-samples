from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class AdministratorRefStructure:
    """
    Type for a reference to an ORGANISATION with administrative
    responsibility.
    """

    value: str = field()
