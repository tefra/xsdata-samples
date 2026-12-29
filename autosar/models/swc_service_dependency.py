from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .bsw_mgr_needs import BswMgrNeeds
from .category_string import CategoryString
from .charge_manager_needs import ChargeManagerNeeds
from .com_mgr_user_needs import ComMgrUserNeeds
from .crypto_certificate_key_slot_needs import CryptoCertificateKeySlotNeeds
from .crypto_key_management_needs import CryptoKeyManagementNeeds
from .crypto_service_job_needs import CryptoServiceJobNeeds
from .crypto_service_needs import CryptoServiceNeeds
from .diagnostic_clear_condition_needs import DiagnosticClearConditionNeeds
from .diagnostic_communication_manager_needs import (
    DiagnosticCommunicationManagerNeeds,
)
from .diagnostic_component_needs import DiagnosticComponentNeeds
from .diagnostic_control_needs import DiagnosticControlNeeds
from .diagnostic_enable_condition_needs import DiagnosticEnableConditionNeeds
from .diagnostic_event_info_needs import DiagnosticEventInfoNeeds
from .diagnostic_event_manager_needs import DiagnosticEventManagerNeeds
from .diagnostic_event_needs import DiagnosticEventNeeds
from .diagnostic_extended_data_record_needs import (
    DiagnosticExtendedDataRecordNeeds,
)
from .diagnostic_generic_uds_needs import DiagnosticGenericUdsNeeds
from .diagnostic_indicator_needs import DiagnosticIndicatorNeeds
from .diagnostic_io_control_needs import DiagnosticIoControlNeeds
from .diagnostic_operation_cycle_needs import DiagnosticOperationCycleNeeds
from .diagnostic_request_file_transfer_needs import (
    DiagnosticRequestFileTransferNeeds,
)
from .diagnostic_response_on_event_needs import DiagnosticResponseOnEventNeeds
from .diagnostic_routine_needs import DiagnosticRoutineNeeds
from .diagnostic_storage_condition_needs import DiagnosticStorageConditionNeeds
from .diagnostic_upload_download_needs import DiagnosticUploadDownloadNeeds
from .diagnostic_value_needs import DiagnosticValueNeeds
from .diagnostics_communication_security_needs import (
    DiagnosticsCommunicationSecurityNeeds,
)
from .dlt_user_needs import DltUserNeeds
from .do_ip_activation_line_needs import DoIpActivationLineNeeds
from .do_ip_gid_needs import DoIpGidNeeds
from .do_ip_gid_synchronization_needs import DoIpGidSynchronizationNeeds
from .do_ip_power_mode_status_needs import DoIpPowerModeStatusNeeds
from .do_ip_routing_activation_authentication_needs import (
    DoIpRoutingActivationAuthenticationNeeds,
)
from .do_ip_routing_activation_confirmation_needs import (
    DoIpRoutingActivationConfirmationNeeds,
)
from .dtc_status_change_notification_needs import (
    DtcStatusChangeNotificationNeeds,
)
from .ecu_state_mgr_user_needs import EcuStateMgrUserNeeds
from .error_tracer_needs import ErrorTracerNeeds
from .function_inhibition_availability_needs import (
    FunctionInhibitionAvailabilityNeeds,
)
from .function_inhibition_needs import FunctionInhibitionNeeds
from .further_action_byte_needs import FurtherActionByteNeeds
from .general_purpose_timer_service_needs import (
    GeneralPurposeTimerServiceNeeds,
)
from .global_supervision_needs import GlobalSupervisionNeeds
from .hardware_test_needs import HardwareTestNeeds
from .identifier import Identifier
from .ids_mgr_custom_timestamp_needs import IdsMgrCustomTimestampNeeds
from .ids_mgr_needs import IdsMgrNeeds
from .indicator_status_needs import IndicatorStatusNeeds
from .j_1939_dcm_dm_19_support import J1939DcmDm19Support
from .j_1939_rm_incoming_request_service_needs import (
    J1939RmIncomingRequestServiceNeeds,
)
from .j_1939_rm_outgoing_request_service_needs import (
    J1939RmOutgoingRequestServiceNeeds,
)
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .nv_block_needs import NvBlockNeeds
from .obd_control_service_needs import ObdControlServiceNeeds
from .obd_info_service_needs import ObdInfoServiceNeeds
from .obd_monitor_service_needs import ObdMonitorServiceNeeds
from .obd_pid_service_needs import ObdPidServiceNeeds
from .obd_ratio_denominator_needs import ObdRatioDenominatorNeeds
from .obd_ratio_service_needs import ObdRatioServiceNeeds
from .port_group_subtypes_enum import PortGroupSubtypesEnum
from .ref import Ref
from .role_based_data_assignment import RoleBasedDataAssignment
from .role_based_data_type_assignment import RoleBasedDataTypeAssignment
from .role_based_port_assignment import RoleBasedPortAssignment
from .secure_on_board_communication_needs import (
    SecureOnBoardCommunicationNeeds,
)
from .service_diagnostic_relevance_enum import ServiceDiagnosticRelevanceEnum
from .short_name_fragment import ShortNameFragment
from .supervised_entity_checkpoint_needs import SupervisedEntityCheckpointNeeds
from .supervised_entity_needs import SupervisedEntityNeeds
from .symbolic_name_props import SymbolicNameProps
from .sync_time_base_mgr_user_needs import SyncTimeBaseMgrUserNeeds
from .v_2_x_data_manager_needs import V2XDataManagerNeeds
from .v_2_x_fac_user_needs import V2XFacUserNeeds
from .v_2_x_m_user_needs import V2XMUserNeeds
from .vendor_specific_service_needs import VendorSpecificServiceNeeds
from .warning_indicator_requested_bit_needs import (
    WarningIndicatorRequestedBitNeeds,
)

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SwcServiceDependency:
    """
    Specialization of ServiceDependency in the context of an
    SwcInternalBehavior.

    It allows to associate ports, port groups and (in special cases) data
    defined for an atomic software component to a given ServiceNeeds
    element.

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
    :ivar assigned_data_types: This is the role of the assignment data
        type in the given context. The upper multiplicity of this role
        has been increased to * due to resolving an atpVariation
        stereotype. The previous value was 1.
    :ivar diagnostic_relevance: If this attribute indicates a relevance
        for diagnostics then the integrator has a much easier time
        identifying the candidates for the configuration of the
        diagnostic stack.

        Example: identification of mode conditions (e.g. communication
        between application and BswM) relevant for the Dcm.
    :ivar symbolic_name_props: This attribute can be taken to contribute
        to the creation of symbolic name values.
    :ivar assigned_datas: Defines the role of an associated data object
        of the same component.
    :ivar assigned_ports: Defines the role of an associated port of the
        same component.
    :ivar represented_port_group_ref: This reference specifies an
        association between the ServiceNeeeds and a PortGroup, for
        example to request a communication mode which applies for
        communication via these ports. The referred PortGroup shall be
        local to this atomic SWC, but via the links between the
        PortGroups, a tool can evaluate this information such that all
        the ports linked via this port group on the same ECU can be
        found.
    :ivar service_needs: The associated ServiceNeeds.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        SwcInternalBehavior.serviceDependency Not Applicable for:
        AdaptiveSwcInternalBehavior.serviceDependency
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
        name = "SWC-SERVICE-DEPENDENCY"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: SwcServiceDependency.ShortNameFragments | None = (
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
    annotations: SwcServiceDependency.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    assigned_data_types: SwcServiceDependency.AssignedDataTypes | None = field(
        default=None,
        metadata={
            "name": "ASSIGNED-DATA-TYPES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    diagnostic_relevance: ServiceDiagnosticRelevanceEnum | None = field(
        default=None,
        metadata={
            "name": "DIAGNOSTIC-RELEVANCE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    symbolic_name_props: SymbolicNameProps | None = field(
        default=None,
        metadata={
            "name": "SYMBOLIC-NAME-PROPS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    assigned_datas: SwcServiceDependency.AssignedDatas | None = field(
        default=None,
        metadata={
            "name": "ASSIGNED-DATAS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    assigned_ports: SwcServiceDependency.AssignedPorts | None = field(
        default=None,
        metadata={
            "name": "ASSIGNED-PORTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    represented_port_group_ref: (
        SwcServiceDependency.RepresentedPortGroupRef | None
    ) = field(
        default=None,
        metadata={
            "name": "REPRESENTED-PORT-GROUP-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    service_needs: SwcServiceDependency.ServiceNeeds | None = field(
        default=None,
        metadata={
            "name": "SERVICE-NEEDS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    variation_point: VariationPoint | None = field(
        default=None,
        metadata={
            "name": "VARIATION-POINT",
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
    class AssignedDataTypes:
        role_based_data_type_assignment: list[RoleBasedDataTypeAssignment] = (
            field(
                default_factory=list,
                metadata={
                    "name": "ROLE-BASED-DATA-TYPE-ASSIGNMENT",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )

    @dataclass(kw_only=True)
    class AssignedDatas:
        role_based_data_assignment: list[RoleBasedDataAssignment] = field(
            default_factory=list,
            metadata={
                "name": "ROLE-BASED-DATA-ASSIGNMENT",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class AssignedPorts:
        role_based_port_assignment: list[RoleBasedPortAssignment] = field(
            default_factory=list,
            metadata={
                "name": "ROLE-BASED-PORT-ASSIGNMENT",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class RepresentedPortGroupRef(Ref):
        dest: PortGroupSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class ServiceNeeds:
        choice: (
            BswMgrNeeds
            | ChargeManagerNeeds
            | ComMgrUserNeeds
            | CryptoCertificateKeySlotNeeds
            | CryptoKeyManagementNeeds
            | CryptoServiceJobNeeds
            | CryptoServiceNeeds
            | DiagnosticClearConditionNeeds
            | DiagnosticCommunicationManagerNeeds
            | DiagnosticComponentNeeds
            | DiagnosticControlNeeds
            | DiagnosticEnableConditionNeeds
            | DiagnosticEventInfoNeeds
            | DiagnosticEventManagerNeeds
            | DiagnosticEventNeeds
            | DiagnosticExtendedDataRecordNeeds
            | DiagnosticGenericUdsNeeds
            | DiagnosticIndicatorNeeds
            | DiagnosticIoControlNeeds
            | DiagnosticOperationCycleNeeds
            | DiagnosticRequestFileTransferNeeds
            | DiagnosticResponseOnEventNeeds
            | DiagnosticRoutineNeeds
            | DiagnosticStorageConditionNeeds
            | DiagnosticUploadDownloadNeeds
            | DiagnosticValueNeeds
            | DiagnosticsCommunicationSecurityNeeds
            | DltUserNeeds
            | DoIpActivationLineNeeds
            | DoIpGidNeeds
            | DoIpGidSynchronizationNeeds
            | DoIpPowerModeStatusNeeds
            | DoIpRoutingActivationAuthenticationNeeds
            | DoIpRoutingActivationConfirmationNeeds
            | DtcStatusChangeNotificationNeeds
            | EcuStateMgrUserNeeds
            | ErrorTracerNeeds
            | FunctionInhibitionAvailabilityNeeds
            | FunctionInhibitionNeeds
            | FurtherActionByteNeeds
            | GeneralPurposeTimerServiceNeeds
            | GlobalSupervisionNeeds
            | HardwareTestNeeds
            | IdsMgrCustomTimestampNeeds
            | IdsMgrNeeds
            | IndicatorStatusNeeds
            | J1939DcmDm19Support
            | J1939RmIncomingRequestServiceNeeds
            | J1939RmOutgoingRequestServiceNeeds
            | NvBlockNeeds
            | ObdControlServiceNeeds
            | ObdInfoServiceNeeds
            | ObdMonitorServiceNeeds
            | ObdPidServiceNeeds
            | ObdRatioDenominatorNeeds
            | ObdRatioServiceNeeds
            | SecureOnBoardCommunicationNeeds
            | SupervisedEntityCheckpointNeeds
            | SupervisedEntityNeeds
            | SyncTimeBaseMgrUserNeeds
            | V2XDataManagerNeeds
            | V2XFacUserNeeds
            | V2XMUserNeeds
            | VendorSpecificServiceNeeds
            | WarningIndicatorRequestedBitNeeds
            | None
        ) = field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "BSW-MGR-NEEDS",
                        "type": BswMgrNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CHARGE-MANAGER-NEEDS",
                        "type": ChargeManagerNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COM-MGR-USER-NEEDS",
                        "type": ComMgrUserNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-CERTIFICATE-KEY-SLOT-NEEDS",
                        "type": CryptoCertificateKeySlotNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-KEY-MANAGEMENT-NEEDS",
                        "type": CryptoKeyManagementNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-SERVICE-JOB-NEEDS",
                        "type": CryptoServiceJobNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-SERVICE-NEEDS",
                        "type": CryptoServiceNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-CLEAR-CONDITION-NEEDS",
                        "type": DiagnosticClearConditionNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-COMMUNICATION-MANAGER-NEEDS",
                        "type": DiagnosticCommunicationManagerNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-COMPONENT-NEEDS",
                        "type": DiagnosticComponentNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-CONTROL-NEEDS",
                        "type": DiagnosticControlNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-ENABLE-CONDITION-NEEDS",
                        "type": DiagnosticEnableConditionNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EVENT-INFO-NEEDS",
                        "type": DiagnosticEventInfoNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EVENT-MANAGER-NEEDS",
                        "type": DiagnosticEventManagerNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EVENT-NEEDS",
                        "type": DiagnosticEventNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EXTENDED-DATA-RECORD-NEEDS",
                        "type": DiagnosticExtendedDataRecordNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-GENERIC-UDS-NEEDS",
                        "type": DiagnosticGenericUdsNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-INDICATOR-NEEDS",
                        "type": DiagnosticIndicatorNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-IO-CONTROL-NEEDS",
                        "type": DiagnosticIoControlNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-OPERATION-CYCLE-NEEDS",
                        "type": DiagnosticOperationCycleNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-FILE-TRANSFER-NEEDS",
                        "type": DiagnosticRequestFileTransferNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-RESPONSE-ON-EVENT-NEEDS",
                        "type": DiagnosticResponseOnEventNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-ROUTINE-NEEDS",
                        "type": DiagnosticRoutineNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-STORAGE-CONDITION-NEEDS",
                        "type": DiagnosticStorageConditionNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-UPLOAD-DOWNLOAD-NEEDS",
                        "type": DiagnosticUploadDownloadNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-VALUE-NEEDS",
                        "type": DiagnosticValueNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTICS-COMMUNICATION-SECURITY-NEEDS",
                        "type": DiagnosticsCommunicationSecurityNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DLT-USER-NEEDS",
                        "type": DltUserNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DO-IP-ACTIVATION-LINE-NEEDS",
                        "type": DoIpActivationLineNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DO-IP-GID-NEEDS",
                        "type": DoIpGidNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DO-IP-GID-SYNCHRONIZATION-NEEDS",
                        "type": DoIpGidSynchronizationNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DO-IP-POWER-MODE-STATUS-NEEDS",
                        "type": DoIpPowerModeStatusNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DO-IP-ROUTING-ACTIVATION-AUTHENTICATION-NEEDS",
                        "type": DoIpRoutingActivationAuthenticationNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DO-IP-ROUTING-ACTIVATION-CONFIRMATION-NEEDS",
                        "type": DoIpRoutingActivationConfirmationNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DTC-STATUS-CHANGE-NOTIFICATION-NEEDS",
                        "type": DtcStatusChangeNotificationNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECU-STATE-MGR-USER-NEEDS",
                        "type": EcuStateMgrUserNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ERROR-TRACER-NEEDS",
                        "type": ErrorTracerNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FUNCTION-INHIBITION-AVAILABILITY-NEEDS",
                        "type": FunctionInhibitionAvailabilityNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FUNCTION-INHIBITION-NEEDS",
                        "type": FunctionInhibitionNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FURTHER-ACTION-BYTE-NEEDS",
                        "type": FurtherActionByteNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "GENERAL-PURPOSE-TIMER-SERVICE-NEEDS",
                        "type": GeneralPurposeTimerServiceNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "GLOBAL-SUPERVISION-NEEDS",
                        "type": GlobalSupervisionNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "HARDWARE-TEST-NEEDS",
                        "type": HardwareTestNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IDS-MGR-CUSTOM-TIMESTAMP-NEEDS",
                        "type": IdsMgrCustomTimestampNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IDS-MGR-NEEDS",
                        "type": IdsMgrNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "INDICATOR-STATUS-NEEDS",
                        "type": IndicatorStatusNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "J-1939-DCM-DM-19-SUPPORT",
                        "type": J1939DcmDm19Support,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "J-1939-RM-INCOMING-REQUEST-SERVICE-NEEDS",
                        "type": J1939RmIncomingRequestServiceNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "J-1939-RM-OUTGOING-REQUEST-SERVICE-NEEDS",
                        "type": J1939RmOutgoingRequestServiceNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "NV-BLOCK-NEEDS",
                        "type": NvBlockNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "OBD-CONTROL-SERVICE-NEEDS",
                        "type": ObdControlServiceNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "OBD-INFO-SERVICE-NEEDS",
                        "type": ObdInfoServiceNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "OBD-MONITOR-SERVICE-NEEDS",
                        "type": ObdMonitorServiceNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "OBD-PID-SERVICE-NEEDS",
                        "type": ObdPidServiceNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "OBD-RATIO-DENOMINATOR-NEEDS",
                        "type": ObdRatioDenominatorNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "OBD-RATIO-SERVICE-NEEDS",
                        "type": ObdRatioServiceNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SECURE-ON-BOARD-COMMUNICATION-NEEDS",
                        "type": SecureOnBoardCommunicationNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SUPERVISED-ENTITY-CHECKPOINT-NEEDS",
                        "type": SupervisedEntityCheckpointNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SUPERVISED-ENTITY-NEEDS",
                        "type": SupervisedEntityNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SYNC-TIME-BASE-MGR-USER-NEEDS",
                        "type": SyncTimeBaseMgrUserNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "V-2-X-DATA-MANAGER-NEEDS",
                        "type": V2XDataManagerNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "V-2-X-FAC-USER-NEEDS",
                        "type": V2XFacUserNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "V-2-X-M-USER-NEEDS",
                        "type": V2XMUserNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "VENDOR-SPECIFIC-SERVICE-NEEDS",
                        "type": VendorSpecificServiceNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "WARNING-INDICATOR-REQUESTED-BIT-NEEDS",
                        "type": WarningIndicatorRequestedBitNeeds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )
