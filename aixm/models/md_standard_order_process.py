from __future__ import annotations

from dataclasses import dataclass

from aixm.models.md_standard_order_process_type import (
    MdStandardOrderProcessType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdStandardOrderProcess(MdStandardOrderProcessType):
    class Meta:
        name = "MD_StandardOrderProcess"
        namespace = "http://www.isotc211.org/2005/gmd"
