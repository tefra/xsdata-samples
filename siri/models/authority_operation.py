from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.activity import Activity
from siri.models.authority_operation_type_enum import (
    AuthorityOperationTypeEnum,
)
from siri.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class AuthorityOperation(Activity):
    authority_operation_type: AuthorityOperationTypeEnum = field(
        metadata={
            "name": "authorityOperationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    authority_operation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "authorityOperationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
