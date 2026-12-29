from __future__ import annotations

from dataclasses import dataclass

from .log_ref_structure import LogRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LogRef(LogRefStructure):
    """
    Reference to a LOG.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
