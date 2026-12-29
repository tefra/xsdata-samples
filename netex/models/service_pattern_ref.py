from __future__ import annotations

from dataclasses import dataclass

from .service_pattern_ref_structure import ServicePatternRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServicePatternRef(ServicePatternRefStructure):
    """
    Reference to a SERVICE PATTERN.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
