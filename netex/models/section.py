from __future__ import annotations

from dataclasses import dataclass

from .sections_in_sequence_rel_structure import SectionVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Section(SectionVersionStructure):
    """
    A shared sequence of LINKS or POINTs. +v1.1.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
