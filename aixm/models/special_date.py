from __future__ import annotations

from dataclasses import dataclass

from aixm.models.special_date_type import SpecialDateType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SpecialDate(SpecialDateType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
