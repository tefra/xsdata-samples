from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_single_xml_cell import CtSingleXmlCell

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSingleXmlCells:
    class Meta:
        name = "CT_SingleXmlCells"

    single_xml_cell: list[CtSingleXmlCell] = field(
        default_factory=list,
        metadata={
            "name": "singleXmlCell",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
