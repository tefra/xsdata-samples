from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_on_off1 import StOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTrackChangesView:
    class Meta:
        name = "CT_TrackChangesView"

    markup: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    comments: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    ins_del: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "insDel",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    formatting: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    ink_annotations: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "inkAnnotations",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
