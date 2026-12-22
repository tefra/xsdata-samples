from __future__ import annotations

from dataclasses import dataclass

from siri.models.info_link_structure_1 import InfoLinkStructure1

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class InfoLink(InfoLinkStructure1):
    """
    Info Link.
    """

    class Meta:
        namespace = "http://www.ifopt.org.uk/ifopt"
