from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CodespaceRefStructure:
    """
    Type for a reference to a CODESPACE.

    Attributes:
        value:
        ref: Identifier of CODESPACE i.e. namespace of identifiers.
    """

    value: str = field()
    ref: str = field(
        metadata={
            "type": "Attribute",
        }
    )
