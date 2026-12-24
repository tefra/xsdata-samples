from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

__NAMESPACE__ = "http://www.isotc211.org/2005/gts"


@dataclass(kw_only=True)
class TmPeriodDuration:
    class Meta:
        name = "TM_PeriodDuration"
        namespace = "http://www.isotc211.org/2005/gts"

    value: XmlDuration = field()
