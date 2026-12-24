from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.authority_for_aerial_refuelling import (
    AuthorityForAerialRefuelling,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AuthorityForAerialRefuellingPropertyType(AbstractAixmpropertyType):
    authority_for_aerial_refuelling: AuthorityForAerialRefuelling | None = (
        field(
            metadata={
                "name": "AuthorityForAerialRefuelling",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
            }
        )
    )
