from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .empty_type_1 import EmptyType1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CapabilityRequestPolicyStructure:
    """
    Type for Common Request Policy capabilities.

    Attributes:
        national_language: National languages supported by service.
        translations: Whether producer can provide multiple translations
            of NL text elements +SIRI 2.0
        gml_coordinate_format_or_wgs_decimal_degrees:
    """

    national_language: Sequence[str] = field(
        default_factory=list,
        metadata={
            "name": "NationalLanguage",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
    translations: bool | None = field(
        default=None,
        metadata={
            "name": "Translations",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    gml_coordinate_format_or_wgs_decimal_degrees: str | EmptyType1 = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "GmlCoordinateFormat",
                    "type": str,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "WgsDecimalDegrees",
                    "type": EmptyType1,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        }
    )
