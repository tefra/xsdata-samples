from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_band_fmt import CtBandFmt

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtBandFmts:
    class Meta:
        name = "CT_BandFmts"

    band_fmt: list[CtBandFmt] = field(
        default_factory=list,
        metadata={
            "name": "bandFmt",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
