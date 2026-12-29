from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_recipients import CtRecipients

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class Recipients(CtRecipients):
    class Meta:
        name = "recipients"
        namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )
