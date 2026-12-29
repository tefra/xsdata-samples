from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_inset_mode import StInsetMode
from ooxml.models.st_true_false import StTrueFalse
from ooxml.models.txbx_content import TxbxContent

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class CtTextbox:
    class Meta:
        name = "CT_Textbox"

    txbx_content_or_local_element: TxbxContent | object | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "txbxContent",
                    "type": TxbxContent,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##local",
                },
            ),
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    style: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    inset: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    singleclick: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    insetmode: StInsetMode = field(
        default=StInsetMode.CUSTOM,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
