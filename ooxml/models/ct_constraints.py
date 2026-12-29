from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_constraint import CtConstraint

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtConstraints:
    class Meta:
        name = "CT_Constraints"

    constr: list[CtConstraint] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
