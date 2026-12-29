from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_mail_merge_odso_fmdfield_type import (
    StMailMergeOdsoFmdfieldType,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtMailMergeOdsoFmdfieldType:
    class Meta:
        name = "CT_MailMergeOdsoFMDFieldType"

    val: StMailMergeOdsoFmdfieldType = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
