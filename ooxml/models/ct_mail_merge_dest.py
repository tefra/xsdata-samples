from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_mail_merge_dest import StMailMergeDest

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtMailMergeDest:
    class Meta:
        name = "CT_MailMergeDest"

    val: StMailMergeDest = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
