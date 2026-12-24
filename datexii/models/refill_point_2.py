from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.delivery_unit_enum_4 import DeliveryUnitEnum4
from datexii.models.energy_product import EnergyProduct
from datexii.models.extension_type import ExtensionType
from datexii.models.facility_2 import Facility2
from datexii.models.multilingual_string import MultilingualString
from datexii.models.reservation_type_enum_4 import ReservationTypeEnum4

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class RefillPoint2(Facility2):
    class Meta:
        name = "RefillPoint"

    delivery_unit: DeliveryUnitEnum4 = field(
        metadata={
            "name": "deliveryUnit",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    maximum_delivery_amount: float | None = field(
        default=None,
        metadata={
            "name": "maximumDeliveryAmount",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    minimum_delivery_amount: float | None = field(
        default=None,
        metadata={
            "name": "minimumDeliveryAmount",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    model_type: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "modelType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    reservation: ReservationTypeEnum4 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_product: list[EnergyProduct] = field(
        default_factory=list,
        metadata={
            "name": "energyProduct",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    refill_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_refillPointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
