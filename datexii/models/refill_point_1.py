from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.delivery_unit_enum_3 import DeliveryUnitEnum3
from datexii.models.extension_type import ExtensionType
from datexii.models.facility_1 import Facility1
from datexii.models.multilingual_string import MultilingualString
from datexii.models.reservation_type_enum_3 import ReservationTypeEnum3
from datexii.models.service_type_1 import ServiceType1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class RefillPoint1(Facility1):
    class Meta:
        name = "RefillPoint"

    delivery_unit: DeliveryUnitEnum3 | None = field(
        default=None,
        metadata={
            "name": "deliveryUnit",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    maximum_delivery_amount: float | None = field(
        default=None,
        metadata={
            "name": "maximumDeliveryAmount",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    minimum_delivery_amount: float | None = field(
        default=None,
        metadata={
            "name": "minimumDeliveryAmount",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    model_type: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "modelType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    reservation: ReservationTypeEnum3 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    service_type: ServiceType1 | None = field(
        default=None,
        metadata={
            "name": "serviceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    refill_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_refillPointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
