from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.measurement_site_table import MeasurementSiteTable
from datexii.models.payload_publication import PayloadPublication

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class MeasurementSiteTablePublication(PayloadPublication):
    header_information: HeaderInformation = field(
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        }
    )
    measurement_site_table: list[MeasurementSiteTable] = field(
        default_factory=list,
        metadata={
            "name": "measurementSiteTable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
            "min_occurs": 1,
        },
    )
    measurement_site_table_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_measurementSiteTablePublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
