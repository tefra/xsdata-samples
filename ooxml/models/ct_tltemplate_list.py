from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tltemplate import CtTltemplate

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTltemplateList:
    class Meta:
        name = "CT_TLTemplateList"

    tmpl: list[CtTltemplate] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
            "max_occurs": 9,
        },
    )
