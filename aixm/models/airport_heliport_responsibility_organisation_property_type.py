from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.airport_heliport_responsibility_organisation import (
    AirportHeliportResponsibilityOrganisation,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportHeliportResponsibilityOrganisationPropertyType(
    AbstractAixmpropertyType
):
    airport_heliport_responsibility_organisation: (
        AirportHeliportResponsibilityOrganisation | None
    ) = field(
        metadata={
            "name": "AirportHeliportResponsibilityOrganisation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
