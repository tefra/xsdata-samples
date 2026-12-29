from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_cross_between import StCrossBetween

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtCrossBetween:
    class Meta:
        name = "CT_CrossBetween"

    val: StCrossBetween = field(
        metadata={
            "type": "Attribute",
        }
    )
