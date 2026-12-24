from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_restricted_service_facility_set_ref_structure_type import (
    NameOfClassRestrictedServiceFacilitySetRefStructureType,
)
from .service_facility_set_ref_structure import ServiceFacilitySetRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RestrictedServiceFacilitySetRefStructure(ServiceFacilitySetRefStructure):
    name_of_ref_class: NameOfClassRestrictedServiceFacilitySetRefStructureType = field(
        default=NameOfClassRestrictedServiceFacilitySetRefStructureType.RESTRICTED_SERVICE_FACILITY_SET,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
