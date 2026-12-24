from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.measurement_site_table_versioned_reference_1 import (
    MeasurementSiteTableVersionedReference1,
)
from datexii.models.payload_publication import PayloadPublication
from datexii.models.site_measurements import SiteMeasurements

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class MeasuredDataPublication(PayloadPublication):
    measurement_site_table_reference: list[
        MeasurementSiteTableVersionedReference1
    ] = field(
        default_factory=list,
        metadata={
            "name": "measurementSiteTableReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
            "min_occurs": 1,
        },
    )
    header_information: HeaderInformation = field(
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        }
    )
    site_measurements: list[SiteMeasurements] = field(
        default_factory=list,
        metadata={
            "name": "siteMeasurements",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
            "min_occurs": 1,
        },
    )
    measured_data_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_measuredDataPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
