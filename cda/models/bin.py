from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.any import AnyType
from cda.models.binary_data_encoding import BinaryDataEncoding

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class Bin(AnyType):
    """
    Binary data is a raw block of bits.

    Binary data is a protected type that MUST not be used outside the data
    type specification.

    :ivar representation: Specifies the representation of the binary
        data that is the content of the binary data value.
    :ivar content:
    """

    class Meta:
        name = "BIN"

    representation: BinaryDataEncoding = field(
        default=BinaryDataEncoding.TXT,
        metadata={
            "type": "Attribute",
        },
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )
