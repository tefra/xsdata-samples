from __future__ import annotations

from dataclasses import dataclass

from siri.models.site_ref_structure import SiteRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SiteRef(SiteRefStructure):
    """
    Reference to a SITE.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
