from __future__ import annotations

from dataclasses import dataclass, field

from sabre.models.origin_destination_information_tpa_extensions_group_segment_type_code import (
    OriginDestinationInformationTpaExtensionsGroupSegmentTypeCode,
)

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class OriginDestinationInformationTpaExtensionsGroupSegmentType:
    """
    Attributes:
        code: "Code" can be "ARUNK", "O" for normal, or "X" for
            connection.
    """

    class Meta:
        global_type = False

    code: (
        OriginDestinationInformationTpaExtensionsGroupSegmentTypeCode | None
    ) = field(
        default=None,
        metadata={
            "name": "Code",
            "type": "Attribute",
        },
    )
