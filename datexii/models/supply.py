from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_versioned_reference_3 import (
    FacilityObjectVersionedReference3,
)
from datexii.models.supply_view_type_enum_2 import SupplyViewTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class Supply:
    quantity: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    view_type: SupplyViewTypeEnum2 = field(
        metadata={
            "name": "viewType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    start_valid_usage_period: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "startValidUsagePeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    end_valid_usage_period: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "endValidUsagePeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    spaces_reference: list[FacilityObjectVersionedReference3] = field(
        default_factory=list,
        metadata={
            "name": "spacesReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    supply_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_supplyExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
