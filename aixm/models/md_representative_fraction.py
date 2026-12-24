from __future__ import annotations

from dataclasses import dataclass

from aixm.models.md_representative_fraction_type import (
    MdRepresentativeFractionType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdRepresentativeFraction(MdRepresentativeFractionType):
    class Meta:
        name = "MD_RepresentativeFraction"
        namespace = "http://www.isotc211.org/2005/gmd"
