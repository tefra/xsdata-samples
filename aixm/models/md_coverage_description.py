from __future__ import annotations

from dataclasses import dataclass

from aixm.models.md_coverage_description_type import MdCoverageDescriptionType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdCoverageDescription(MdCoverageDescriptionType):
    class Meta:
        name = "MD_CoverageDescription"
        namespace = "http://www.isotc211.org/2005/gmd"
