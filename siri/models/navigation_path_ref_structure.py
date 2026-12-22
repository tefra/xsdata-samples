from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class NavigationPathRefStructure:
    """
    Type for reference to a NAVIGATION PATH.
    """

    value: str = field()
