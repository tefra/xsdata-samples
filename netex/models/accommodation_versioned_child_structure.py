from __future__ import annotations

from dataclasses import dataclass, field

from .accommodation_facility import AccommodationFacility
from .berth_facility import BerthFacility
from .class_of_use_ref import ClassOfUseRef
from .couchette_facility import CouchetteFacility
from .entity_in_version_structure import VersionedChildStructure
from .fare_class import FareClass
from .gender_limitation import GenderLimitation
from .multilingual_string import MultilingualString
from .nuisance_facility_list import NuisanceFacilityList
from .passenger_comms_facility_list import PassengerCommsFacilityList
from .restricted_service_facility_set_ref import (
    RestrictedServiceFacilitySetRef,
)
from .sanitary_facility_enumeration import SanitaryFacilityEnumeration
from .service_facility_set_ref import ServiceFacilitySetRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccommodationVersionedChildStructure(VersionedChildStructure):
    """
    Type for allowed combinations of ACCOMMODATION.

    Attributes:
        name: Name of Accommodation +v1.1
        service_facility_set_ref:
        fare_class: Fare class of ACCOMMODATION.
        class_of_use_ref:
        accommodation_facility: Type of ACCOMMODATION. . Default is
            seating.
        couchette_facility: Type of Couchette.
        maximum_number_of_berths:
        berth_facility: Classification of BERTH FACILITY.
        shower_facility:
        toilet_facility: Toilet facilities for ACCOMMODATION.
        gender_limitation:
        nuisance_facility_list:
        passenger_comms_facility_list:
    """

    class Meta:
        name = "Accommodation_VersionedChildStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    service_facility_set_ref: (
        RestrictedServiceFacilitySetRef | ServiceFacilitySetRef | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "RestrictedServiceFacilitySetRef",
                    "type": RestrictedServiceFacilitySetRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ServiceFacilitySetRef",
                    "type": ServiceFacilitySetRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    fare_class: FareClass | None = field(
        default=None,
        metadata={
            "name": "FareClass",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    class_of_use_ref: ClassOfUseRef | None = field(
        default=None,
        metadata={
            "name": "ClassOfUseRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    accommodation_facility: AccommodationFacility | None = field(
        default=None,
        metadata={
            "name": "AccommodationFacility",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    couchette_facility: CouchetteFacility | None = field(
        default=None,
        metadata={
            "name": "CouchetteFacility",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_number_of_berths: int | None = field(
        default=None,
        metadata={
            "name": "MaximumNumberOfBerths",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    berth_facility: BerthFacility | None = field(
        default=None,
        metadata={
            "name": "BerthFacility",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    shower_facility: SanitaryFacilityEnumeration | None = field(
        default=None,
        metadata={
            "name": "ShowerFacility",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "none",
        },
    )
    toilet_facility: SanitaryFacilityEnumeration | None = field(
        default=None,
        metadata={
            "name": "ToiletFacility",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "none",
        },
    )
    gender_limitation: GenderLimitation | None = field(
        default=None,
        metadata={
            "name": "GenderLimitation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    nuisance_facility_list: NuisanceFacilityList | None = field(
        default=None,
        metadata={
            "name": "NuisanceFacilityList",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    passenger_comms_facility_list: PassengerCommsFacilityList | None = field(
        default=None,
        metadata={
            "name": "PassengerCommsFacilityList",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
