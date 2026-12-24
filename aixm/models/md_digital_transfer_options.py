from __future__ import annotations

from dataclasses import dataclass

from aixm.models.md_digital_transfer_options_type import (
    MdDigitalTransferOptionsType,
)

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdDigitalTransferOptions(MdDigitalTransferOptionsType):
    class Meta:
        name = "MD_DigitalTransferOptions"
        namespace = "http://www.isotc211.org/2005/gmd"
