from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .delta_value import DeltaValue

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeltaValuesRelStructure:
    """
    A collection of one or more DELTA VALUEs.
    """

    class Meta:
        name = "deltaValues_RelStructure"

    delta_value: Sequence[DeltaValue] = field(
        default_factory=list,
        metadata={
            "name": "DeltaValue",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
