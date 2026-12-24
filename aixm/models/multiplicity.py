from __future__ import annotations

from dataclasses import dataclass

from aixm.models.multiplicity_type import MultiplicityType

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class Multiplicity(MultiplicityType):
    class Meta:
        namespace = "http://www.isotc211.org/2005/gco"
