from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFileRecoveryPr:
    class Meta:
        name = "CT_FileRecoveryPr"

    auto_recover: bool = field(
        default=True,
        metadata={
            "name": "autoRecover",
            "type": "Attribute",
        },
    )
    crash_save: bool = field(
        default=False,
        metadata={
            "name": "crashSave",
            "type": "Attribute",
        },
    )
    data_extract_load: bool = field(
        default=False,
        metadata={
            "name": "dataExtractLoad",
            "type": "Attribute",
        },
    )
    repair_load: bool = field(
        default=False,
        metadata={
            "name": "repairLoad",
            "type": "Attribute",
        },
    )
