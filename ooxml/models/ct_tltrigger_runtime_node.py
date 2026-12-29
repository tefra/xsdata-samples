from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_tltrigger_runtime_node import StTltriggerRuntimeNode

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTltriggerRuntimeNode:
    class Meta:
        name = "CT_TLTriggerRuntimeNode"

    val: StTltriggerRuntimeNode = field(
        metadata={
            "type": "Attribute",
        }
    )
