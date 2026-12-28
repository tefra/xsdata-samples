from __future__ import annotations

from dataclasses import dataclass, field

from .diagnostic_access_permission_subtypes_enum import (
    DiagnosticAccessPermissionSubtypesEnum,
)
from .diagnostic_sovd_content_subtypes_enum import (
    DiagnosticSovdContentSubtypesEnum,
)
from .ref import Ref

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DiagnosticSovdOperationGetStatus:
    """
    This class represents the "get status" primitive of an SOVD operation.

    :ivar request_argument_ref: Ths reference identifies the arguments
        applicable for the operation request.
    :ivar response_argument_ref: Ths reference identifies the arguments
        applicable for the operation response.
    :ivar access_permission_ref: This reference identifies the
        applicable access permission.
    :ivar s: Checksum calculated by the user's tool environment for an
        ArObject. May be used in an own tool environment to determine if
        an ArObject has changed. The checksum has no semantic meaning
        for an AUTOSAR model and there is no requirement for AUTOSAR
        tools to manage the checksum.
    :ivar t: Timestamp calculated by the user's tool environment for an
        ArObject. May be used in an own tool environment to determine
        the last change of an ArObject. The timestamp has no semantic
        meaning for an AUTOSAR model and there is no requirement for
        AUTOSAR tools to manage the timestamp.
    """

    class Meta:
        name = "DIAGNOSTIC-SOVD-OPERATION-GET-STATUS"

    request_argument_ref: (
        DiagnosticSovdOperationGetStatus.RequestArgumentRef | None
    ) = field(
        default=None,
        metadata={
            "name": "REQUEST-ARGUMENT-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    response_argument_ref: (
        DiagnosticSovdOperationGetStatus.ResponseArgumentRef | None
    ) = field(
        default=None,
        metadata={
            "name": "RESPONSE-ARGUMENT-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    access_permission_ref: (
        DiagnosticSovdOperationGetStatus.AccessPermissionRef | None
    ) = field(
        default=None,
        metadata={
            "name": "ACCESS-PERMISSION-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    s: str | None = field(
        default=None,
        metadata={
            "name": "S",
            "type": "Attribute",
        },
    )
    t: str | None = field(
        default=None,
        metadata={
            "name": "T",
            "type": "Attribute",
            "pattern": r"^(?:([0-9]{4}-[0-9]{2}-[0-9]{2})(T[0-9]{2}:[0-9]{2}:[0-9]{2}(Z|([+\-][0-9]{2}:[0-9]{2})))?)$",
        },
    )

    @dataclass(kw_only=True)
    class RequestArgumentRef(Ref):
        dest: DiagnosticSovdContentSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class ResponseArgumentRef(Ref):
        dest: DiagnosticSovdContentSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class AccessPermissionRef(Ref):
        dest: DiagnosticAccessPermissionSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
