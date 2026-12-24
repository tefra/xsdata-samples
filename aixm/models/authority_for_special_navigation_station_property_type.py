from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.authority_for_special_navigation_station import (
    AuthorityForSpecialNavigationStation,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AuthorityForSpecialNavigationStationPropertyType(
    AbstractAixmpropertyType
):
    authority_for_special_navigation_station: (
        AuthorityForSpecialNavigationStation | None
    ) = field(
        metadata={
            "name": "AuthorityForSpecialNavigationStation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
