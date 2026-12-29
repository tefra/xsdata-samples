from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtWorkbookProtection:
    class Meta:
        name = "CT_WorkbookProtection"

    workbook_password: bytes | None = field(
        default=None,
        metadata={
            "name": "workbookPassword",
            "type": "Attribute",
            "length": 2,
            "format": "base16",
        },
    )
    workbook_password_character_set: str | None = field(
        default=None,
        metadata={
            "name": "workbookPasswordCharacterSet",
            "type": "Attribute",
        },
    )
    revisions_password: bytes | None = field(
        default=None,
        metadata={
            "name": "revisionsPassword",
            "type": "Attribute",
            "length": 2,
            "format": "base16",
        },
    )
    revisions_password_character_set: str | None = field(
        default=None,
        metadata={
            "name": "revisionsPasswordCharacterSet",
            "type": "Attribute",
        },
    )
    lock_structure: bool = field(
        default=False,
        metadata={
            "name": "lockStructure",
            "type": "Attribute",
        },
    )
    lock_windows: bool = field(
        default=False,
        metadata={
            "name": "lockWindows",
            "type": "Attribute",
        },
    )
    lock_revision: bool = field(
        default=False,
        metadata={
            "name": "lockRevision",
            "type": "Attribute",
        },
    )
    revisions_algorithm_name: str | None = field(
        default=None,
        metadata={
            "name": "revisionsAlgorithmName",
            "type": "Attribute",
        },
    )
    revisions_hash_value: bytes | None = field(
        default=None,
        metadata={
            "name": "revisionsHashValue",
            "type": "Attribute",
            "format": "base64",
        },
    )
    revisions_salt_value: bytes | None = field(
        default=None,
        metadata={
            "name": "revisionsSaltValue",
            "type": "Attribute",
            "format": "base64",
        },
    )
    revisions_spin_count: int | None = field(
        default=None,
        metadata={
            "name": "revisionsSpinCount",
            "type": "Attribute",
        },
    )
    workbook_algorithm_name: str | None = field(
        default=None,
        metadata={
            "name": "workbookAlgorithmName",
            "type": "Attribute",
        },
    )
    workbook_hash_value: bytes | None = field(
        default=None,
        metadata={
            "name": "workbookHashValue",
            "type": "Attribute",
            "format": "base64",
        },
    )
    workbook_salt_value: bytes | None = field(
        default=None,
        metadata={
            "name": "workbookSaltValue",
            "type": "Attribute",
            "format": "base64",
        },
    )
    workbook_spin_count: int | None = field(
        default=None,
        metadata={
            "name": "workbookSpinCount",
            "type": "Attribute",
        },
    )
