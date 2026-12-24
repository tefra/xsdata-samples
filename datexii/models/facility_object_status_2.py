from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_versioned_reference_2 import (
    FacilityObjectVersionedReference2,
)
from datexii.models.fault import Fault
from datexii.models.multilingual_string import MultilingualString
from datexii.models.opening_status_enum_4 import OpeningStatusEnum4
from datexii.models.operating_hours_2 import OperatingHours2
from datexii.models.operation_status_enum_4 import OperationStatusEnum4
from datexii.models.rates_2 import Rates2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class FacilityObjectStatus2:
    class Meta:
        name = "FacilityObjectStatus"

    reference: FacilityObjectVersionedReference2 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    last_updated: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "lastUpdated",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    opening_status: OpeningStatusEnum4 | None = field(
        default=None,
        metadata={
            "name": "openingStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    operation_status: OperationStatusEnum4 | None = field(
        default=None,
        metadata={
            "name": "operationStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    regular_operating_hours_in_force: bool | None = field(
        default=None,
        metadata={
            "name": "regularOperatingHoursInForce",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    status_description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "statusDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    new_operating_hours: OperatingHours2 | None = field(
        default=None,
        metadata={
            "name": "newOperatingHours",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    new_rates: Rates2 | None = field(
        default=None,
        metadata={
            "name": "newRates",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    fault: Fault | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    facility_object_status_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_facilityObjectStatusExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
