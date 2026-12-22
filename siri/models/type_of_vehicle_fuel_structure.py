from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.type_of_fuel_enumeration import TypeOfFuelEnumeration
from siri.models.type_of_value_structure import TypeOfValueStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TypeOfVehicleFuelStructure:
    """
    Classification of vehicle energy type.

    See Transmodel TypeOfFuel. (since SIRI 2.1).

    :ivar type_of_fuel: Values for vehicle fuel type. Use of 'other'
        requires the additional open ended OtherTypeOfFuel to be filled.
    :ivar other_type_of_fuel: An arbitrary vehicle fuel classification.
    """

    type_of_fuel: TypeOfFuelEnumeration = field(
        metadata={
            "name": "TypeOfFuel",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    other_type_of_fuel: TypeOfValueStructure | None = field(
        default=None,
        metadata={
            "name": "OtherTypeOfFuel",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
