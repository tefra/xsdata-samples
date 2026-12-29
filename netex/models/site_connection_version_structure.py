from __future__ import annotations

from dataclasses import dataclass, field

from .navigation_paths_rel_structure import NavigationPathsRelStructure
from .site_connection_end_structure import SiteConnectionEndStructure
from .transfer_version_structure import TransferVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SiteConnectionVersionStructure(TransferVersionStructure):
    """
    Type for a SITE CONNECTION.

    Attributes:
        from_value: Origin end of SITE CONNECTION.
        to: Destination end of SITE CONNECTION.
        navigation_paths: NAVIGATION PATHs between SITEs.
    """

    class Meta:
        name = "SiteConnection_VersionStructure"

    from_value: SiteConnectionEndStructure | None = field(
        default=None,
        metadata={
            "name": "From",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    to: SiteConnectionEndStructure | None = field(
        default=None,
        metadata={
            "name": "To",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    navigation_paths: NavigationPathsRelStructure | None = field(
        default=None,
        metadata={
            "name": "navigationPaths",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
