from __future__ import annotations

from dataclasses import dataclass

from .site_structure_version_structure import SiteStructureVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SiteStructure(SiteStructureVersionStructure):
    """
    A building or a separate part thereof within a SITE. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
