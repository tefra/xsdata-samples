from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_permission_structure import (
    AbstractPermissionStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.line_permissions import LinePermissions
from siri.models.operator_permissions import OperatorPermissions

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationExchangeServicePermissionStructure(AbstractPermissionStructure):
    """
    Type for Situation Exchange Service Permissions.
    """

    operator_permissions: OperatorPermissions = field(
        metadata={
            "name": "OperatorPermissions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    line_permissions: LinePermissions = field(
        metadata={
            "name": "LinePermissions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
