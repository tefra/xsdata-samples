from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_mail_merge_source_type import StMailMergeSourceType

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtMailMergeSourceType:
    class Meta:
        name = "CT_MailMergeSourceType"

    val: StMailMergeSourceType = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
