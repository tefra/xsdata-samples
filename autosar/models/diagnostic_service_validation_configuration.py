from __future__ import annotations

from dataclasses import dataclass, field

from .diagnostic_service_validation_mapping_subtypes_enum import (
    DiagnosticServiceValidationMappingSubtypesEnum,
)
from .diagnostic_sovd_service_validation_port_mapping_subtypes_enum import (
    DiagnosticSovdServiceValidationPortMappingSubtypesEnum,
)
from .ref import Ref

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DiagnosticServiceValidationConfiguration:
    """
    This meta-class has the ability to configure the order of
    manufacturer/supplier-checks.

    :ivar manufacturer_validation_order_refs: This reference defines the
        order in which validations created by manufacturer are executed.
    :ivar sovd_validation_order_refs: This reference defines the order
        in which validations of SOVD requests are executed.
    :ivar supplier_validation_order_refs: This reference defines the
        order in which validations created by supplier are executed.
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
        name = "DIAGNOSTIC-SERVICE-VALIDATION-CONFIGURATION"

    manufacturer_validation_order_refs: (
        DiagnosticServiceValidationConfiguration.ManufacturerValidationOrderRefs
        | None
    ) = field(
        default=None,
        metadata={
            "name": "MANUFACTURER-VALIDATION-ORDER-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    sovd_validation_order_refs: (
        DiagnosticServiceValidationConfiguration.SovdValidationOrderRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "SOVD-VALIDATION-ORDER-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    supplier_validation_order_refs: (
        DiagnosticServiceValidationConfiguration.SupplierValidationOrderRefs
        | None
    ) = field(
        default=None,
        metadata={
            "name": "SUPPLIER-VALIDATION-ORDER-REFS",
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
    class ManufacturerValidationOrderRefs:
        manufacturer_validation_order_ref: list[
            DiagnosticServiceValidationConfiguration.ManufacturerValidationOrderRefs.ManufacturerValidationOrderRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "MANUFACTURER-VALIDATION-ORDER-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class ManufacturerValidationOrderRef(Ref):
            dest: DiagnosticServiceValidationMappingSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class SovdValidationOrderRefs:
        sovd_validation_order_ref: list[
            DiagnosticServiceValidationConfiguration.SovdValidationOrderRefs.SovdValidationOrderRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "SOVD-VALIDATION-ORDER-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class SovdValidationOrderRef(Ref):
            dest: DiagnosticSovdServiceValidationPortMappingSubtypesEnum = (
                field(
                    metadata={
                        "name": "DEST",
                        "type": "Attribute",
                    }
                )
            )

    @dataclass(kw_only=True)
    class SupplierValidationOrderRefs:
        supplier_validation_order_ref: list[
            DiagnosticServiceValidationConfiguration.SupplierValidationOrderRefs.SupplierValidationOrderRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "SUPPLIER-VALIDATION-ORDER-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class SupplierValidationOrderRef(Ref):
            dest: DiagnosticServiceValidationMappingSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )
