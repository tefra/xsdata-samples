from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_versioned_reference_1 import (
    FacilityObjectVersionedReference1,
)
from datexii.models.fault import Fault
from datexii.models.multilingual_string import MultilingualString
from datexii.models.opening_status_enum_3 import OpeningStatusEnum3
from datexii.models.operating_hours_1 import OperatingHours1
from datexii.models.rates_1 import Rates1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class FacilityObjectStatus1:
    class Meta:
        name = "FacilityObjectStatus"

    reference: FacilityObjectVersionedReference1 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        }
    )
    last_updated: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "lastUpdated",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    opening_status: OpeningStatusEnum3 | None = field(
        default=None,
        metadata={
            "name": "openingStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    regular_operating_hours_in_force: bool | None = field(
        default=None,
        metadata={
            "name": "regularOperatingHoursInForce",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    status_description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "statusDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    new_operating_hours: OperatingHours1 | None = field(
        default=None,
        metadata={
            "name": "newOperatingHours",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    new_rates: Rates1 | None = field(
        default=None,
        metadata={
            "name": "newRates",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    fault: Fault | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    facility_object_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_facilityObjectStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
