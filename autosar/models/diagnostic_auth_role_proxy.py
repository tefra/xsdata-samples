from __future__ import annotations

from dataclasses import dataclass, field

from .diagnostic_auth_role_subtypes_enum import DiagnosticAuthRoleSubtypesEnum
from .ref import Ref

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DiagnosticAuthRoleProxy:
    """
    This meta-class indicates that an authentication is generally foreseen.

    The question whether the authentication is done in general or whether
    it is done role-specific depends on the existence of references to
    DiagAuthRole.

    :ivar authentication_role_refs: This reference identifies the
        authenticationRole applicable for the enclosing
        DiagnosticAccessPermission.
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
        name = "DIAGNOSTIC-AUTH-ROLE-PROXY"

    authentication_role_refs: (
        DiagnosticAuthRoleProxy.AuthenticationRoleRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "AUTHENTICATION-ROLE-REFS",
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
    class AuthenticationRoleRefs:
        authentication_role_ref: list[
            DiagnosticAuthRoleProxy.AuthenticationRoleRefs.AuthenticationRoleRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "AUTHENTICATION-ROLE-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class AuthenticationRoleRef(Ref):
            dest: DiagnosticAuthRoleSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )
