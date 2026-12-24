from __future__ import annotations

from dataclasses import dataclass

from aixm.models.authority_for_aerial_refuelling_type import (
    AuthorityForAerialRefuellingType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AuthorityForAerialRefuelling(AuthorityForAerialRefuellingType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
