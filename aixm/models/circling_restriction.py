from __future__ import annotations

from dataclasses import dataclass

from aixm.models.circling_restriction_type import CirclingRestrictionType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CirclingRestriction(CirclingRestrictionType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
