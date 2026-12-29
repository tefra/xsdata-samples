from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_band_fmts import CtBandFmts
from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_extension_list_1 import CtExtensionList1
from ooxml.models.ct_surface_ser import CtSurfaceSer
from ooxml.models.ct_unsigned_int import CtUnsignedInt

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtSurface3Dchart:
    class Meta:
        name = "CT_Surface3DChart"

    wireframe: CtBoolean2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    ser: list[CtSurfaceSer] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    band_fmts: CtBandFmts | None = field(
        default=None,
        metadata={
            "name": "bandFmts",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
    ax_id: list[CtUnsignedInt] = field(
        default_factory=list,
        metadata={
            "name": "axId",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
            "min_occurs": 3,
            "max_occurs": 3,
        },
    )
    ext_lst: CtExtensionList1 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chart",
        },
    )
