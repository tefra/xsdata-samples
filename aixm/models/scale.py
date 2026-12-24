from __future__ import annotations

from dataclasses import dataclass

from aixm.models.scale_type import ScaleType

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class Scale(ScaleType):
    class Meta:
        namespace = "http://www.isotc211.org/2005/gco"
