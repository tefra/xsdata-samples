from __future__ import annotations

from dataclasses import dataclass, field

from .private_code import PrivateCode

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AliasStructure:
    """
    Alternative Private Code for a STOP PLACE.

    Attributes:
        private_code: DEPRECATED - use privateCodes. -v2.0
        identifier_type: Type of identifier.
    """

    private_code: PrivateCode = field(
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    identifier_type: str | None = field(
        default=None,
        metadata={
            "name": "IdentifierType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
