from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DeliveryVariantStructure:
    """
    Type for Delivery Variant (since SIRI 2.0).

    :ivar variant_type: Classification of DELIVERY VARIANT (since SIRI
        2.0).
    :ivar content: Variant text. SIRI v".0
    """

    variant_type: str | None = field(
        default=None,
        metadata={
            "name": "VariantType",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    content: NaturalLanguageStringStructure = field(
        metadata={
            "name": "Content",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
