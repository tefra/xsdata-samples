from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class KeyValueStructure:
    """
    Type for a Key List. (since SIRI 2.1).

    :ivar key: Identifier of value e.g. System.
    :ivar value: Value for alternative key.
    :ivar type_of_key: Identifier of type of key.
    """

    key: str = field(
        metadata={
            "name": "Key",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    value: str = field(
        metadata={
            "name": "Value",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    type_of_key: str | None = field(
        default=None,
        metadata={
            "name": "TypeOfKey",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
