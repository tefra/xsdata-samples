from __future__ import annotations

from dataclasses import dataclass

from .interchange_version_structure import InterchangeVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Interchange(InterchangeVersionStructure):
    """
    The scheduled possibility for transfer of passengers between two
    SERVICE JOURNEYs at the same or different STOP POINTs.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
