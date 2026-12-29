from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
)
from .category_string import CategoryString
from .crypto_elliptic_curve_props_subtypes_enum import (
    CryptoEllipticCurvePropsSubtypesEnum,
)
from .crypto_service_certificate_subtypes_enum import (
    CryptoServiceCertificateSubtypesEnum,
)
from .crypto_service_key_subtypes_enum import CryptoServiceKeySubtypesEnum
from .crypto_service_primitive_subtypes_enum import (
    CryptoServicePrimitiveSubtypesEnum,
)
from .crypto_signature_scheme_subtypes_enum import (
    CryptoSignatureSchemeSubtypesEnum,
)
from .identifier import Identifier
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .positive_integer import PositiveInteger
from .ref import Ref
from .short_name_fragment import ShortNameFragment
from .string import String
from .tls_crypto_cipher_suite_props import TlsCryptoCipherSuiteProps
from .tls_psk_identity import TlsPskIdentity
from .tls_version_enum import TlsVersionEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class TlsCryptoCipherSuite:
    """
    This meta-class represents a cipher suite for describing cryptographic
    operations in the context of establishing a connection of
    ApplicationEndpoints that is protected by TLS.

    :ivar short_name: This specifies an identifying shortName for the
        object. It needs to be unique within its context and is intended
        for humans but even more for technical reference.
    :ivar short_name_fragments: This specifies how the
        Referrable.shortName is composed of several shortNameFragments.
    :ivar long_name: This specifies the long name of the object. Long
        name is targeted to human readers and acts like a headline.
    :ivar desc: This represents a general but brief (one paragraph)
        description what the object in question is about. It is only one
        paragraph! Desc is intended to be collected into overview
        tables. This property helps a human reader to identify the
        object in question.

        More elaborate documentation, (in particular how the object is
        built or used) should go to "introduction".
    :ivar category: The category is a keyword that specializes the
        semantics of the Identifiable. It affects the expected existence
        of attributes and the applicability of constraints.
    :ivar admin_data: This represents the administrative data for the
        identifiable object.
    :ivar introduction: This represents more information about how the
        object in question is built or is used. Therefore it is a
        DocumentationBlock.
    :ivar annotations: Possibility to provide additional notes while
        defining a model element (e.g. the ECU Configuration Parameter
        Values). These are not intended as documentation but are mere
        design notes.
    :ivar authentication_key_ref: This reference identifies the private
        key or pre-shared key used for authentication.
    :ivar authentication_ref: This reference identifies the crypto
        service primitive for the generation and verification of MACs.
    :ivar certificate_ref: This reference identifies the applicable
        local certificate.
    :ivar cipher_suite_id: Identification of the CipherSuite according
        to the IANA assignments list.
    :ivar cipher_suite_short_label: Name of the CipherSuite according to
        the IANA assignments list.
    :ivar elliptic_curve_refs: This references point to the properties
        of elliptic curves.
    :ivar encryption_ref: This reference identifies the crypto service
        primitive for the execution of encryption.
    :ivar key_exchange_authentication_refs: This reference identifies
        the crypto service primitives for the generation and
        verification of signatures during the key exchange algorithm.
    :ivar key_exchange_refs: This reference identifies the individual
        (i.e. per cipher suite) crypto service primitive for the
        execution of key exchange during the handshake phase.
    :ivar pre_shared_key_ref: This reference identifies the applicable
        cryptographic key if the handshake is based on the existence of
        a pre-shared key (PSK)
    :ivar priority: This attribute identifies the priority of the cipher
        suite. Range: 1..65535. Lower values represent higher
        priorities.
    :ivar props: The aggregated TlsCryptoCipherSuiteProps provide
        details for the TLS Cipher Suite.
    :ivar psk_identity: Pre-shared key identity shared during the
        handshake among the communication parties, to establish a TLS
        connection if the handshake is based on the existence of a
        pre-shared key.
    :ivar remote_certificate_ref: This reference identifies the
        applicable remote certificate.
    :ivar signature_scheme_refs: This reference points to the properties
        of a TLS Signature Scheme.
    :ivar version: This attribute supports the definition of the
        applicable version of TLS.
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
    :ivar uuid: The purpose of this attribute is to provide a globally
        unique identifier for an instance of a meta-class. The values of
        this attribute should be globally unique strings prefixed by the
        type of identifier. For example, to include a DCE UUID as
        defined by The Open Group, the UUID would be preceded by "DCE:".
        The values of this attribute may be used to support merging of
        different AUTOSAR models. The form of the UUID (Universally
        Unique Identifier) is taken from a standard defined by the Open
        Group (was Open Software Foundation). This standard is widely
        used, including by Microsoft for COM (GUIDs) and by many
        companies for DCE, which is based on CORBA. The method for
        generating these 128-bit IDs is published in the standard and
        the effectiveness and uniqueness of the IDs is not in practice
        disputed. If the id namespace is omitted, DCE is assumed. An
        example is "DCE:2fac1234-31f8-11b4-a222-08002b34c003". The uuid
        attribute has no semantic meaning for an AUTOSAR model and there
        is no requirement for AUTOSAR tools to manage the timestamp.
    """

    class Meta:
        name = "TLS-CRYPTO-CIPHER-SUITE"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: TlsCryptoCipherSuite.ShortNameFragments | None = (
        field(
            default=None,
            metadata={
                "name": "SHORT-NAME-FRAGMENTS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    long_name: MultilanguageLongName | None = field(
        default=None,
        metadata={
            "name": "LONG-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    desc: MultiLanguageOverviewParagraph | None = field(
        default=None,
        metadata={
            "name": "DESC",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    category: CategoryString | None = field(
        default=None,
        metadata={
            "name": "CATEGORY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    admin_data: AdminData | None = field(
        default=None,
        metadata={
            "name": "ADMIN-DATA",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    introduction: DocumentationBlock | None = field(
        default=None,
        metadata={
            "name": "INTRODUCTION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    annotations: TlsCryptoCipherSuite.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    authentication_key_ref: (
        TlsCryptoCipherSuite.AuthenticationKeyRef | None
    ) = field(
        default=None,
        metadata={
            "name": "AUTHENTICATION-KEY-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    authentication_ref: TlsCryptoCipherSuite.AuthenticationRef | None = field(
        default=None,
        metadata={
            "name": "AUTHENTICATION-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    certificate_ref: TlsCryptoCipherSuite.CertificateRef | None = field(
        default=None,
        metadata={
            "name": "CERTIFICATE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    cipher_suite_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "CIPHER-SUITE-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    cipher_suite_short_label: String | None = field(
        default=None,
        metadata={
            "name": "CIPHER-SUITE-SHORT-LABEL",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    elliptic_curve_refs: TlsCryptoCipherSuite.EllipticCurveRefs | None = field(
        default=None,
        metadata={
            "name": "ELLIPTIC-CURVE-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    encryption_ref: TlsCryptoCipherSuite.EncryptionRef | None = field(
        default=None,
        metadata={
            "name": "ENCRYPTION-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    key_exchange_authentication_refs: (
        TlsCryptoCipherSuite.KeyExchangeAuthenticationRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "KEY-EXCHANGE-AUTHENTICATION-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    key_exchange_refs: TlsCryptoCipherSuite.KeyExchangeRefs | None = field(
        default=None,
        metadata={
            "name": "KEY-EXCHANGE-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pre_shared_key_ref: TlsCryptoCipherSuite.PreSharedKeyRef | None = field(
        default=None,
        metadata={
            "name": "PRE-SHARED-KEY-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    priority: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "PRIORITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    props: TlsCryptoCipherSuiteProps | None = field(
        default=None,
        metadata={
            "name": "PROPS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    psk_identity: TlsPskIdentity | None = field(
        default=None,
        metadata={
            "name": "PSK-IDENTITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    remote_certificate_ref: (
        TlsCryptoCipherSuite.RemoteCertificateRef | None
    ) = field(
        default=None,
        metadata={
            "name": "REMOTE-CERTIFICATE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    signature_scheme_refs: TlsCryptoCipherSuite.SignatureSchemeRefs | None = (
        field(
            default=None,
            metadata={
                "name": "SIGNATURE-SCHEME-REFS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    version: TlsVersionEnum | None = field(
        default=None,
        metadata={
            "name": "VERSION",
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
    uuid: str | None = field(
        default=None,
        metadata={
            "name": "UUID",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class ShortNameFragments:
        short_name_fragment: list[ShortNameFragment] = field(
            default_factory=list,
            metadata={
                "name": "SHORT-NAME-FRAGMENT",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class Annotations:
        annotation: list[Annotation] = field(
            default_factory=list,
            metadata={
                "name": "ANNOTATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class AuthenticationKeyRef(Ref):
        dest: CryptoServiceKeySubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class AuthenticationRef(Ref):
        dest: CryptoServicePrimitiveSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class CertificateRef(Ref):
        dest: CryptoServiceCertificateSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class EllipticCurveRefs:
        elliptic_curve_ref: list[
            TlsCryptoCipherSuite.EllipticCurveRefs.EllipticCurveRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "ELLIPTIC-CURVE-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class EllipticCurveRef(Ref):
            dest: CryptoEllipticCurvePropsSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class EncryptionRef(Ref):
        dest: CryptoServicePrimitiveSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class KeyExchangeAuthenticationRefs:
        key_exchange_authentication_ref: list[
            TlsCryptoCipherSuite.KeyExchangeAuthenticationRefs.KeyExchangeAuthenticationRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "KEY-EXCHANGE-AUTHENTICATION-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class KeyExchangeAuthenticationRef(Ref):
            dest: CryptoServicePrimitiveSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class KeyExchangeRefs:
        key_exchange_ref: list[
            TlsCryptoCipherSuite.KeyExchangeRefs.KeyExchangeRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "KEY-EXCHANGE-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class KeyExchangeRef(Ref):
            dest: CryptoServicePrimitiveSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class PreSharedKeyRef(Ref):
        dest: CryptoServiceKeySubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class RemoteCertificateRef(Ref):
        dest: CryptoServiceCertificateSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class SignatureSchemeRefs:
        signature_scheme_ref: list[
            TlsCryptoCipherSuite.SignatureSchemeRefs.SignatureSchemeRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "SIGNATURE-SCHEME-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class SignatureSchemeRef(Ref):
            dest: CryptoSignatureSchemeSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )
