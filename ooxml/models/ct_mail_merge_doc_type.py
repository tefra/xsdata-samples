from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_mail_merge_doc_type import StMailMergeDocType

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtMailMergeDocType:
    class Meta:
        name = "CT_MailMergeDocType"

    val: StMailMergeDocType = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
