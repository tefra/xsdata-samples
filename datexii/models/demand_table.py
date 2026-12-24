from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime, XmlDuration

from datexii.models.demand_space_type import DemandSpaceType
from datexii.models.demand_type import DemandType
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class DemandTable:
    frequency: XmlDuration | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    timestamp: XmlDateTime = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    demand_type: list[DemandType] = field(
        default_factory=list,
        metadata={
            "name": "demandType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    demand_space_type: list[DemandSpaceType] = field(
        default_factory=list,
        metadata={
            "name": "demandSpaceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    demand_table_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_demandTableExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
