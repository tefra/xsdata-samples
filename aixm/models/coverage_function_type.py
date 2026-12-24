from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.coverage_mapping_rule import CoverageMappingRule
from aixm.models.grid_function import GridFunction
from aixm.models.mapping_rule import MappingRule

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class CoverageFunctionType:
    mapping_rule_or_coverage_mapping_rule_or_grid_function: (
        MappingRule | CoverageMappingRule | GridFunction | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "MappingRule",
                    "type": MappingRule,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "CoverageMappingRule",
                    "type": CoverageMappingRule,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "GridFunction",
                    "type": GridFunction,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
