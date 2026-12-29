from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_textbox import CtTextbox

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Textbox(CtTextbox):
    class Meta:
        name = "textbox"
        namespace = "urn:schemas-microsoft-com:vml"
