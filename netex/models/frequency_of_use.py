from __future__ import annotations

from dataclasses import dataclass, field

from .frequency_of_use_version_structure import FrequencyOfUseVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FrequencyOfUse(FrequencyOfUseVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
