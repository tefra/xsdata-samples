from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_doc_part_behaviors import CtDocPartBehaviors
from ooxml.models.ct_doc_part_category import CtDocPartCategory
from ooxml.models.ct_doc_part_name import CtDocPartName
from ooxml.models.ct_doc_part_types import CtDocPartTypes
from ooxml.models.ct_guid import CtGuid
from ooxml.models.ct_string_2 import CtString2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtDocPartPr:
    class Meta:
        name = "CT_DocPartPr"

    name: CtDocPartName = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    style: CtString2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    category: CtDocPartCategory | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    types: CtDocPartTypes | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    behaviors: CtDocPartBehaviors | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    description: CtString2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    guid: CtGuid | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
