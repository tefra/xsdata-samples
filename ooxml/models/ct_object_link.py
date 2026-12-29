from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_object_embed import CtObjectEmbed
from ooxml.models.st_object_update_mode import StObjectUpdateMode
from ooxml.models.st_on_off1 import StOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtObjectLink(CtObjectEmbed):
    class Meta:
        name = "CT_ObjectLink"

    update_mode: StObjectUpdateMode = field(
        metadata={
            "name": "updateMode",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    locked_field: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "lockedField",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
