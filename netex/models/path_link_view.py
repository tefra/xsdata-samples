from __future__ import annotations

from dataclasses import dataclass

from .generic_path_link_derived_view_structure import (
    GenericPathLinkDerivedViewStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PathLinkView(GenericPathLinkDerivedViewStructure):
    """
    A VIEW of a PATH LINK used to select items for presentation.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
