from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class OriginDestinationInformationTpaExtensionsGroupMaxOneWayOptions:
    class Meta:
        global_type = False

    value: int = field(
        metadata={
            "name": "Value",
            "type": "Attribute",
        }
    )
