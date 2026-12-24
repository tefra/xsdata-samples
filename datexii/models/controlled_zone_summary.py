from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.point_coordinates import PointCoordinates

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class ControlledZoneSummary:
    city_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "cityName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    informal_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "informalName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    url_for_further_information: str | None = field(
        default=None,
        metadata={
            "name": "urlForFurtherInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    location_for_display: PointCoordinates | None = field(
        default=None,
        metadata={
            "name": "locationForDisplay",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    controlled_zone_summary_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_controlledZoneSummaryExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
