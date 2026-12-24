from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.hierarchy_element_general import HierarchyElementGeneral
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ParkingTable:
    name: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    version_time: XmlDateTime = field(
        metadata={
            "name": "versionTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    information_manager: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "informationManager",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    hierarchy_element_general: list[HierarchyElementGeneral] = field(
        default_factory=list,
        metadata={
            "name": "hierarchyElementGeneral",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
            "min_occurs": 1,
        },
    )
    parking_table_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_parkingTableExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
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
