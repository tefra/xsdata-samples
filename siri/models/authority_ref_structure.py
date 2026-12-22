from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class AuthorityRefStructure:
    """
    Type for a reference to an AUTHORITY.
    """

    value: str = field(
        metadata={
            "max_length": 2,
        }
    )
