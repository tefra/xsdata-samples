from __future__ import annotations

from dataclasses import dataclass, field

from .ubl_xad_es01903v132_201601_2_5 import (
    CertIdlistV2Type,
    CertificateValues,
    ObjectIdentifierType,
    RevocationValues,
    XadEstimeStampType,
)
from .ubl_xmldsig_core_schema_2_5 import DigestMethod

__NAMESPACE__ = "http://uri.etsi.org/01903/v1.4.1#"


@dataclass(frozen=True, kw_only=True)
class RecomputedDigestValueType:
    value: bytes = field(
        metadata={
            "format": "base64",
        }
    )
    order: int = field(
        metadata={
            "name": "Order",
            "type": "Attribute",
        }
    )


@dataclass(frozen=True, kw_only=True)
class ArchiveTimeStamp(XadEstimeStampType):
    class Meta:
        namespace = "http://uri.etsi.org/01903/v1.4.1#"


@dataclass(frozen=True, kw_only=True)
class CompleteCertificateRefsTypeV2:
    cert_refs: CertIdlistV2Type = field(
        metadata={
            "name": "CertRefs",
            "type": "Element",
            "namespace": "http://uri.etsi.org/01903/v1.4.1#",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "name": "Id",
            "type": "Attribute",
            "id": True,
        },
    )


@dataclass(frozen=True, kw_only=True)
class RecomputedDigestValue(RecomputedDigestValueType):
    class Meta:
        namespace = "http://uri.etsi.org/01903/v1.4.1#"


@dataclass(frozen=True, kw_only=True)
class RefsOnlyTimeStampV2(XadEstimeStampType):
    class Meta:
        namespace = "http://uri.etsi.org/01903/v1.4.1#"


@dataclass(frozen=True, kw_only=True)
class SpdocSpecification(ObjectIdentifierType):
    class Meta:
        name = "SPDocSpecification"
        namespace = "http://uri.etsi.org/01903/v1.4.1#"


@dataclass(frozen=True, kw_only=True)
class SigAndRefsTimeStampV2(XadEstimeStampType):
    class Meta:
        namespace = "http://uri.etsi.org/01903/v1.4.1#"


@dataclass(frozen=True, kw_only=True)
class ValidationDataType:
    certificate_values: CertificateValues | None = field(
        default=None,
        metadata={
            "name": "CertificateValues",
            "type": "Element",
            "namespace": "http://uri.etsi.org/01903/v1.3.2#",
        },
    )
    revocation_values: RevocationValues | None = field(
        default=None,
        metadata={
            "name": "RevocationValues",
            "type": "Element",
            "namespace": "http://uri.etsi.org/01903/v1.3.2#",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "name": "Id",
            "type": "Attribute",
            "id": True,
        },
    )
    uri: str | None = field(
        default=None,
        metadata={
            "name": "URI",
            "type": "Attribute",
        },
    )


@dataclass(frozen=True, kw_only=True)
class AttributeCertificateRefsV2(CompleteCertificateRefsTypeV2):
    class Meta:
        namespace = "http://uri.etsi.org/01903/v1.4.1#"


@dataclass(frozen=True, kw_only=True)
class CompleteCertificateRefsV2(CompleteCertificateRefsTypeV2):
    class Meta:
        namespace = "http://uri.etsi.org/01903/v1.4.1#"


@dataclass(frozen=True, kw_only=True)
class RenewedDigestsType:
    digest_method: DigestMethod = field(
        metadata={
            "name": "DigestMethod",
            "type": "Element",
            "namespace": "http://www.w3.org/2000/09/xmldsig#",
        }
    )
    recomputed_digest_value: tuple[RecomputedDigestValue, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "RecomputedDigestValue",
            "type": "Element",
            "namespace": "http://uri.etsi.org/01903/v1.4.1#",
            "min_occurs": 1,
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "name": "Id",
            "type": "Attribute",
            "id": True,
        },
    )


@dataclass(frozen=True, kw_only=True)
class SignaturePolicyStoreType:
    spdoc_specification: SpdocSpecification = field(
        metadata={
            "name": "SPDocSpecification",
            "type": "Element",
            "namespace": "http://uri.etsi.org/01903/v1.4.1#",
        }
    )
    signature_policy_document_or_sig_pol_doc_local_uri: bytes | str = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "SignaturePolicyDocument",
                    "type": bytes,
                    "namespace": "http://uri.etsi.org/01903/v1.4.1#",
                    "format": "base64",
                },
                {
                    "name": "SigPolDocLocalURI",
                    "type": str,
                    "namespace": "http://uri.etsi.org/01903/v1.4.1#",
                },
            ),
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "name": "Id",
            "type": "Attribute",
            "id": True,
        },
    )


@dataclass(frozen=True, kw_only=True)
class TimeStampValidationData(ValidationDataType):
    class Meta:
        namespace = "http://uri.etsi.org/01903/v1.4.1#"


@dataclass(frozen=True, kw_only=True)
class RenewedDigests(RenewedDigestsType):
    class Meta:
        namespace = "http://uri.etsi.org/01903/v1.4.1#"


@dataclass(frozen=True, kw_only=True)
class SignaturePolicyStore(SignaturePolicyStoreType):
    class Meta:
        namespace = "http://uri.etsi.org/01903/v1.4.1#"
