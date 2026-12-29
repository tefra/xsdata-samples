from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_revision_header import CtRevisionHeader

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRevisionHeaders:
    class Meta:
        name = "CT_RevisionHeaders"

    header: list[CtRevisionHeader] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    guid: str = field(
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        }
    )
    last_guid: str | None = field(
        default=None,
        metadata={
            "name": "lastGuid",
            "type": "Attribute",
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        },
    )
    shared: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    disk_revisions: bool = field(
        default=False,
        metadata={
            "name": "diskRevisions",
            "type": "Attribute",
        },
    )
    history: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    track_revisions: bool = field(
        default=True,
        metadata={
            "name": "trackRevisions",
            "type": "Attribute",
        },
    )
    exclusive: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    revision_id: int = field(
        default=0,
        metadata={
            "name": "revisionId",
            "type": "Attribute",
        },
    )
    version: int = field(
        default=1,
        metadata={
            "type": "Attribute",
        },
    )
    keep_change_history: bool = field(
        default=True,
        metadata={
            "name": "keepChangeHistory",
            "type": "Attribute",
        },
    )
    protected: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    preserve_history: int = field(
        default=30,
        metadata={
            "name": "preserveHistory",
            "type": "Attribute",
        },
    )
