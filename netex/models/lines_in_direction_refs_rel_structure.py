from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .allowed_line_direction_ref import AllowedLineDirectionRef
from .containment_aggregation_structure import ContainmentAggregationStructure
from .line_in_direction_ref import LineInDirectionRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LinesInDirectionRefsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of LINEs in a specific DIRECTION.
    """

    class Meta:
        name = "linesInDirectionRefs_RelStructure"

    line_in_direction_ref_or_allowed_line_direction_ref: Sequence[
        LineInDirectionRef | AllowedLineDirectionRef
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "LineInDirectionRef",
                    "type": LineInDirectionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "AllowedLineDirectionRef",
                    "type": AllowedLineDirectionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
