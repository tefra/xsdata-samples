from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class AliasStructure:
    """
    Alternative Private Code.

    :ivar private_code: Alternative identifier.
    :ivar identifier_type: Type of Identifier.
    """

    private_code: str = field(
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        }
    )
    identifier_type: str | None = field(
        default=None,
        metadata={
            "name": "IdentifierType",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
