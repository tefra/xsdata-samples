from __future__ import annotations

from dataclasses import dataclass, field

from .timing_algorithm_type_value_structure import (
    TimingAlgorithmTypeValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimingAlgorithmType(TimingAlgorithmTypeValueStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
