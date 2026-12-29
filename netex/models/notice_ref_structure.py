from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_notice_ref_structure_type import (
    NameOfClassNoticeRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class NoticeRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a NOTICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            NoticeRefStructure
    """

    name_of_ref_class: NameOfClassNoticeRefStructureType = field(
        default=NameOfClassNoticeRefStructureType.NOTICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
