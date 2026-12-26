from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.empty_type import EmptyType

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CapabilityRequestPolicyStructure:
    """
    Type for Common Request Policy capabilities.

    :ivar national_language: National languages supported by service.
    :ivar translations: Whether producer can provide multiple
        translations of NL text elements (since SIRI 2.0)
    :ivar gml_coordinate_format_or_wgs_decimal_degrees:
    """

    national_language: list[str] = field(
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
    gml_coordinate_format_or_wgs_decimal_degrees: str | EmptyType = field(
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
                    "type": EmptyType,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        }
    )
