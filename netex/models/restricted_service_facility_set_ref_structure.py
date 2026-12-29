from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_restricted_service_facility_set_ref_structure_type import (
    NameOfClassRestrictedServiceFacilitySetRefStructureType,
)
from .service_facility_set_ref_structure import ServiceFacilitySetRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RestrictedServiceFacilitySetRefStructure(ServiceFacilitySetRefStructure):
    """
    Type for a reference to a restricted SERVICE FACILITY SET.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RestrictedServiceFacilitySetRefStructure
    """

    name_of_ref_class: NameOfClassRestrictedServiceFacilitySetRefStructureType = field(
        default=NameOfClassRestrictedServiceFacilitySetRefStructureType.RESTRICTED_SERVICE_FACILITY_SET,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
