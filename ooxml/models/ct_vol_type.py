from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_vol_main import CtVolMain
from ooxml.models.st_vol_dep_type import StVolDepType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtVolType:
    class Meta:
        name = "CT_VolType"

    main: list[CtVolMain] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    type_value: StVolDepType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
