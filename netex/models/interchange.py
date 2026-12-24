from __future__ import annotations

from dataclasses import dataclass

from .interchange_version_structure import InterchangeVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Interchange(InterchangeVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"
