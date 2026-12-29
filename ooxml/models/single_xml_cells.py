from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_single_xml_cells import CtSingleXmlCells

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class SingleXmlCells(CtSingleXmlCells):
    class Meta:
        name = "singleXmlCells"
        namespace = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
