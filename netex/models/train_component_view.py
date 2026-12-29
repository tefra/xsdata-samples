from __future__ import annotations

from dataclasses import dataclass

from .train_component_derived_view_structure import (
    TrainComponentDerivedViewStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainComponentView(TrainComponentDerivedViewStructure):
    """
    Simplified view of TRAIN COMPONENT +2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
