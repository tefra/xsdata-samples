from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_rel_2 import CtRel2
from ooxml.models.st_hdr_ftr import StHdrFtr

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtHdrFtrRef(CtRel2):
    class Meta:
        name = "CT_HdrFtrRef"

    type_value: StHdrFtr = field(
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
