from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_coverage_type import AbstractCoverageType
from aixm.models.coverage_function import CoverageFunction

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AbstractContinuousCoverageType(AbstractCoverageType):
    coverage_function: CoverageFunction | None = field(
        default=None,
        metadata={
            "name": "coverageFunction",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
