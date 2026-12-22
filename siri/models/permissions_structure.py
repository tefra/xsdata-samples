from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.version_ref_structure import VersionRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PermissionsStructure:
    """
    Type for abstract permissions.

    :ivar permission_version_ref: Version of permission set.
    """

    permission_version_ref: VersionRefStructure | None = field(
        default=None,
        metadata={
            "name": "PermissionVersionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
