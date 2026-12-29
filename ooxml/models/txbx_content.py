from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_txbx_content_1 import CtTxbxContent1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class TxbxContent(CtTxbxContent1):
    class Meta:
        name = "txbxContent"
        namespace = (
            "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        )
