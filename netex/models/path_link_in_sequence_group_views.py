from __future__ import annotations

from dataclasses import dataclass, field

from .path_link_view import PathLinkView

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PathLinkInSequenceGroupViews:
    class Meta:
        global_type = False

    path_link_view: PathLinkView = field(
        metadata={
            "name": "PathLinkView",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
