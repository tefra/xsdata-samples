from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_recipient_data import CtRecipientData

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtRecipients:
    class Meta:
        name = "CT_Recipients"

    recipient_data: list[CtRecipientData] = field(
        default_factory=list,
        metadata={
            "name": "recipientData",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "min_occurs": 1,
        },
    )
