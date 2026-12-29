from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_jc_table import StJcTable

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtJcTable:
    class Meta:
        name = "CT_JcTable"

    val: StJcTable = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
