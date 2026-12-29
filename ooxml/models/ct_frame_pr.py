from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_drop_cap import StDropCap
from ooxml.models.st_hanchor import StHanchor
from ooxml.models.st_height_rule import StHeightRule
from ooxml.models.st_on_off1 import StOnOff1
from ooxml.models.st_vanchor import StVanchor
from ooxml.models.st_wrap import StWrap
from ooxml.models.st_xalign import StXalign
from ooxml.models.st_yalign import StYalign

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFramePr:
    class Meta:
        name = "CT_FramePr"

    drop_cap: StDropCap | None = field(
        default=None,
        metadata={
            "name": "dropCap",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    lines: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    w: int | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    h: int | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    v_space: int | str | None = field(
        default=None,
        metadata={
            "name": "vSpace",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    h_space: int | str | None = field(
        default=None,
        metadata={
            "name": "hSpace",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    wrap: StWrap | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    h_anchor: StHanchor | None = field(
        default=None,
        metadata={
            "name": "hAnchor",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    v_anchor: StVanchor | None = field(
        default=None,
        metadata={
            "name": "vAnchor",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    x: int | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    x_align: StXalign | None = field(
        default=None,
        metadata={
            "name": "xAlign",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    y: int | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    y_align: StYalign | None = field(
        default=None,
        metadata={
            "name": "yAlign",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    h_rule: StHeightRule | None = field(
        default=None,
        metadata={
            "name": "hRule",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    anchor_lock: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "anchorLock",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
