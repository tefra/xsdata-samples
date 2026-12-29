from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_mdx_kpi import CtMdxKpi
from ooxml.models.ct_mdx_memeber_prop import CtMdxMemeberProp
from ooxml.models.ct_mdx_set import CtMdxSet
from ooxml.models.ct_mdx_tuple import CtMdxTuple
from ooxml.models.st_mdx_function_type import StMdxFunctionType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtMdx:
    class Meta:
        name = "CT_Mdx"

    choice: CtMdxTuple | CtMdxSet | CtMdxMemeberProp | CtMdxKpi = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "t",
                    "type": CtMdxTuple,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "ms",
                    "type": CtMdxSet,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "p",
                    "type": CtMdxMemeberProp,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "k",
                    "type": CtMdxKpi,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
            ),
        }
    )
    n: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    f: StMdxFunctionType = field(
        metadata={
            "type": "Attribute",
        }
    )
