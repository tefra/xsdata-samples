from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_mdx_kpiproperty import StMdxKpiproperty

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMdxKpi:
    class Meta:
        name = "CT_MdxKPI"

    n: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    np: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    p: StMdxKpiproperty = field(
        metadata={
            "type": "Attribute",
        }
    )
