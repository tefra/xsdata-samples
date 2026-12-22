from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class InfoLinkStructure1:
    """
    Type for Info Link.
    """

    class Meta:
        name = "InfoLinkStructure"

    value: str = field()
