from decimal import Decimal
from netex.models.fare_class_enumeration import FareClassEnumeration
from netex.models.fuel_type_enumeration import FuelTypeEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.passenger_capacities_rel_structure import PassengerCapacitiesRelStructure
from netex.models.passenger_capacity import PassengerCapacity
from netex.models.transport_type_version_structure import TransportTypeVersionStructure
from netex.models.vehicle_type import VehicleType


obj = VehicleType(
    id='VT',
    version='1',
    name=MultilingualString(
        content=[
            'example',
        ]
    ),
    description=MultilingualString(
        content=[
            'V',
        ]
    ),
    euro_class='Euro 6',
    self_propelled=True,
    fuel_type_or_type_of_fuel=TransportTypeVersionStructure.TypeOfFuel(
        value=FuelTypeEnumeration.DIESEL
    ),
    capacities=PassengerCapacitiesRelStructure(
        passenger_capacity_ref_or_passenger_capacity_or_passenger_vehicle_capacity=[
            PassengerCapacity(
                id='dummy1',
                version='any',
                fare_class=FareClassEnumeration.FIRST_CLASS,
                total_capacity=100,
                seating_capacity=80,
                standing_capacity=20,
                special_place_capacity=4,
                pushchair_capacity=2,
                wheelchair_place_capacity=2
            ),
            PassengerCapacity(
                id='dummy2',
                version='any',
                fare_class=FareClassEnumeration.STANDARD_CLASS,
                total_capacity=300,
                seating_capacity=250,
                standing_capacity=50,
                special_place_capacity=20,
                pushchair_capacity=10,
                wheelchair_place_capacity=10
            ),
        ]
    ),
    low_floor=True,
    has_lift_or_ramp=True,
    has_hoist=False,
    length=Decimal('753543193.128')
)
