from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.measurement_site import MeasurementSite

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class MeasurementSiteTable:
    measurement_site_table_identification: str | None = field(
        default=None,
        metadata={
            "name": "measurementSiteTableIdentification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
            "max_length": 1024,
        },
    )
    measurement_site: list[MeasurementSite] = field(
        default_factory=list,
        metadata={
            "name": "measurementSite",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
            "min_occurs": 1,
        },
    )
    information_manager: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "informationManager",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    measurement_site_table_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_measurementSiteTableExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
