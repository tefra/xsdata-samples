from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class OriginDestinationInformationTpaExtensionsGroupSisterDestinationMileage:
    class Meta:
        global_type = False

    number: int = field(
        metadata={
            "name": "Number",
            "type": "Attribute",
        }
    )
