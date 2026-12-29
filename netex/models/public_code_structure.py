from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PublicCodeStructure:
    """
    Unique identifier that may be communicated to and used by the public.

    Attributes:
        value:
        type_value: Nature of code.
    """

    value: str = field()
    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
