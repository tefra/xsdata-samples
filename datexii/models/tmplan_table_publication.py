from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.payload_publication import PayloadPublication
from datexii.models.tmplan_table import TmplanTable

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class TmplanTablePublication(PayloadPublication):
    header_information: HeaderInformation = field(
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    tmplan_table: list[TmplanTable] = field(
        default_factory=list,
        metadata={
            "name": "tmplanTable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "min_occurs": 1,
        },
    )
    tmplan_table_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tmplanTablePublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
