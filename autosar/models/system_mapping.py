from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .app_os_task_proxy_to_ecu_task_proxy_mapping import (
    AppOsTaskProxyToEcuTaskProxyMapping,
)
from .application_partition_to_ecu_partition_mapping import (
    ApplicationPartitionToEcuPartitionMapping,
)
from .category_string import CategoryString
from .client_server_to_signal_group_mapping import (
    ClientServerToSignalGroupMapping,
)
from .client_server_to_signal_mapping import ClientServerToSignalMapping
from .com_management_mapping import ComManagementMapping
from .common_signal_path import CommonSignalPath
from .component_clustering import ComponentClustering
from .component_separation import ComponentSeparation
from .cp_software_cluster_resource_to_application_partition_mapping import (
    CpSoftwareClusterResourceToApplicationPartitionMapping,
)
from .cp_software_cluster_to_application_partition_mapping import (
    CpSoftwareClusterToApplicationPartitionMapping,
)
from .cp_software_cluster_to_ecu_instance_mapping import (
    CpSoftwareClusterToEcuInstanceMapping,
)
from .cp_software_cluster_to_resource_mapping import (
    CpSoftwareClusterToResourceMapping,
)
from .cyclic_handling_com_data_to_os_task_proxy_mapping import (
    CyclicHandlingComDataToOsTaskProxyMapping,
)
from .dds_cp_i_signal_to_dds_topic_mapping import DdsCpISignalToDdsTopicMapping
from .ecu_mapping import EcuMapping
from .ecu_partition_to_core_mapping import EcuPartitionToCoreMapping
from .ecu_resource_estimation import EcuResourceEstimation
from .forbidden_signal_path import ForbiddenSignalPath
from .identifier import Identifier
from .j_1939_controller_application_to_j_1939_nm_node_mapping import (
    J1939ControllerApplicationToJ1939NmNodeMapping,
)
from .j_1939_controller_application_to_j_1939_node_mapping import (
    J1939ControllerApplicationToJ1939NodeMapping,
)
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .permissible_signal_path import PermissibleSignalPath
from .pnc_mapping import PncMapping
from .port_element_to_communication_resource_mapping import (
    PortElementToCommunicationResourceMapping,
)
from .rte_event_in_system_separation import RteEventInSystemSeparation
from .rte_event_in_system_to_os_task_proxy_mapping import (
    RteEventInSystemToOsTaskProxyMapping,
)
from .sec_oc_crypto_service_mapping import SecOcCryptoServiceMapping
from .sender_receiver_composite_element_to_signal_mapping import (
    SenderReceiverCompositeElementToSignalMapping,
)
from .sender_receiver_to_signal_group_mapping import (
    SenderReceiverToSignalGroupMapping,
)
from .sender_receiver_to_signal_mapping import SenderReceiverToSignalMapping
from .separate_signal_path import SeparateSignalPath
from .short_name_fragment import ShortNameFragment
from .swc_to_application_partition_mapping import (
    SwcToApplicationPartitionMapping,
)
from .swc_to_ecu_mapping import SwcToEcuMapping
from .swc_to_ecu_mapping_constraint import SwcToEcuMappingConstraint
from .swc_to_impl_mapping import SwcToImplMapping
from .system_signal_group_to_communication_resource_mapping import (
    SystemSignalGroupToCommunicationResourceMapping,
)
from .system_signal_to_communication_resource_mapping import (
    SystemSignalToCommunicationResourceMapping,
)
from .tls_crypto_service_mapping import TlsCryptoServiceMapping
from .trigger_to_signal_mapping import TriggerToSignalMapping

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SystemMapping:
    """
    '''begin restrict to CP''' The system mapping aggregates all mapping
    aspects (mapping of SW components to ECUs, mapping of data elements to
    signals, and mapping constraints). '''end restrict to CP''' '''begin
    restrict to AP''' The system mapping aggregates all mapping aspects
    that are relevant in the System Description. '''end restrict to AP'''.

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
    :ivar app_os_task_proxy_to_ecu_task_proxy_mappings: Mapping of an
        OsTaskProxy that was created in the context of a SwComponent to
        an OsTaskProxy that was created in the context of an Ecu.
    :ivar application_partition_to_ecu_partition_mappings: Mapping of
        ApplicationPartitions to EcuPartitions
    :ivar com_management_mappings: Mappings between Mode Management
        PortGroups and communication channels.
    :ivar crypto_service_mappings: This aggregation represents the
        collection of crypto service mappings in the context of the
        enclosing SystemMapping.
    :ivar cyclic_handling_com_data_to_os_task_proxy_mappings: Mapping of
        VariableDataPrototypes to an OsTaskProxy for the Cyclic Handling
        of Communication Data in the RTE.
    :ivar data_mappings: The data mappings defined.
    :ivar dds_i_signal_to_topic_mappings: Collection of
        DdsISignalToDdsTopicMappings.
    :ivar ecu_partition_to_core_mappings: Mapping of EcuPartions to a
        Cores.
    :ivar ecu_resource_mappings: Mapping of hardware related topology
        elements onto their counterpart definitions in the ECU Resource
        Template.

        atpVariation: The ECU Resource type might be variable.
    :ivar j_1939_controller_application_to_j_1939_nm_node_mappings:
        Mapping of a J1939ControllerApplication to a J1939NmNode.
    :ivar j_1939_controller_application_to_j_1939_node_mappings: Mapping
        of a J1939ControllerApplication to a J1939Node.
    :ivar mapping_constraints: Constraints that limit the mapping
        freedom for the mapping of SW components to ECUs.
    :ivar pnc_mappings: Mappings between Virtual Function Clusters and
        Partial Network Clusters.
    :ivar port_element_to_com_resource_mappings: maps a communication
        resource to CP Software Clusters
    :ivar resource_estimations: Resource estimations for this set of
        mappings, zero or one per ECU instance.

        atpVariation: Used ECUs are variable.
    :ivar resource_to_application_partition_mappings: Maps a Software
        Cluster resource to an Application Partition to restrict the
        usage.
    :ivar rte_event_separations: Separation constraint that limits the
        mapping freedom for the mapping of RteEvents to OsTasks in the
        System context.
    :ivar rte_event_to_os_task_proxy_mappings: Constraint that enforces
        a mapping of RteEvent to a particular OsTask in the System
        context.
    :ivar signal_path_constraints: Constraints that limit the mapping
        freedom for the mapping of data elements to signals.
    :ivar software_cluster_to_application_partition_mappings: The
        mapping of ApplicationPartitions to a CpSoftwareCluster.
    :ivar software_cluster_to_resource_mappings: maps a service resource
        to CP Software Clusters
    :ivar sw_cluster_mappings: The mappings of SW cluster to ECUs.
    :ivar sw_impl_mappings: The mappings of AtomicSoftwareComponent
        Instances to Implementations.

        atpVariation: Derived, because SwcToEcuMapping is variable.
    :ivar sw_mappings: The mappings of SW components to ECUs.

        atpVariation: SWC shall be mapped to other ECUs.
    :ivar swc_to_application_partition_mappings: Allows to map a given
        SwComponentPrototype to a formally defined partition at a point
        in time when the corresponding EcuInstance is not yet known or
        defined.
    :ivar system_signal_group_to_com_resource_mappings: Mapping of a
        communication resource to a SystemSignalGroup.
    :ivar system_signal_to_com_resource_mappings: Mapping of a
        communication resource to a SystemSignal.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for: System.mapping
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
        name = "SYSTEM-MAPPING"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: SystemMapping.ShortNameFragments | None = field(
        default=None,
        metadata={
            "name": "SHORT-NAME-FRAGMENTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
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
    annotations: SystemMapping.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    app_os_task_proxy_to_ecu_task_proxy_mappings: (
        SystemMapping.AppOsTaskProxyToEcuTaskProxyMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "APP-OS-TASK-PROXY-TO-ECU-TASK-PROXY-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    application_partition_to_ecu_partition_mappings: (
        SystemMapping.ApplicationPartitionToEcuPartitionMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "APPLICATION-PARTITION-TO-ECU-PARTITION-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    com_management_mappings: SystemMapping.ComManagementMappings | None = (
        field(
            default=None,
            metadata={
                "name": "COM-MANAGEMENT-MAPPINGS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    crypto_service_mappings: SystemMapping.CryptoServiceMappings | None = (
        field(
            default=None,
            metadata={
                "name": "CRYPTO-SERVICE-MAPPINGS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    cyclic_handling_com_data_to_os_task_proxy_mappings: (
        SystemMapping.CyclicHandlingComDataToOsTaskProxyMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "CYCLIC-HANDLING-COM-DATA-TO-OS-TASK-PROXY-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    data_mappings: SystemMapping.DataMappings | None = field(
        default=None,
        metadata={
            "name": "DATA-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    dds_i_signal_to_topic_mappings: (
        SystemMapping.DdsISignalToTopicMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "DDS-I-SIGNAL-TO-TOPIC-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    ecu_partition_to_core_mappings: (
        SystemMapping.EcuPartitionToCoreMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "ECU-PARTITION-TO-CORE-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    ecu_resource_mappings: SystemMapping.EcuResourceMappings | None = field(
        default=None,
        metadata={
            "name": "ECU-RESOURCE-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    j_1939_controller_application_to_j_1939_nm_node_mappings: (
        SystemMapping.J1939ControllerApplicationToJ1939NmNodeMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "J-1939-CONTROLLER-APPLICATION-TO-J-1939-NM-NODE-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    j_1939_controller_application_to_j_1939_node_mappings: (
        SystemMapping.J1939ControllerApplicationToJ1939NodeMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "J-1939-CONTROLLER-APPLICATION-TO-J-1939-NODE-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    mapping_constraints: SystemMapping.MappingConstraints | None = field(
        default=None,
        metadata={
            "name": "MAPPING-CONSTRAINTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pnc_mappings: SystemMapping.PncMappings | None = field(
        default=None,
        metadata={
            "name": "PNC-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    port_element_to_com_resource_mappings: (
        SystemMapping.PortElementToComResourceMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "PORT-ELEMENT-TO-COM-RESOURCE-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    resource_estimations: SystemMapping.ResourceEstimations | None = field(
        default=None,
        metadata={
            "name": "RESOURCE-ESTIMATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    resource_to_application_partition_mappings: (
        SystemMapping.ResourceToApplicationPartitionMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "RESOURCE-TO-APPLICATION-PARTITION-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    rte_event_separations: SystemMapping.RteEventSeparations | None = field(
        default=None,
        metadata={
            "name": "RTE-EVENT-SEPARATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    rte_event_to_os_task_proxy_mappings: (
        SystemMapping.RteEventToOsTaskProxyMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "RTE-EVENT-TO-OS-TASK-PROXY-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    signal_path_constraints: SystemMapping.SignalPathConstraints | None = (
        field(
            default=None,
            metadata={
                "name": "SIGNAL-PATH-CONSTRAINTS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    software_cluster_to_application_partition_mappings: (
        SystemMapping.SoftwareClusterToApplicationPartitionMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "SOFTWARE-CLUSTER-TO-APPLICATION-PARTITION-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    software_cluster_to_resource_mappings: (
        SystemMapping.SoftwareClusterToResourceMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "SOFTWARE-CLUSTER-TO-RESOURCE-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    sw_cluster_mappings: SystemMapping.SwClusterMappings | None = field(
        default=None,
        metadata={
            "name": "SW-CLUSTER-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    sw_impl_mappings: SystemMapping.SwImplMappings | None = field(
        default=None,
        metadata={
            "name": "SW-IMPL-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    sw_mappings: SystemMapping.SwMappings | None = field(
        default=None,
        metadata={
            "name": "SW-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    swc_to_application_partition_mappings: (
        SystemMapping.SwcToApplicationPartitionMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "SWC-TO-APPLICATION-PARTITION-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    system_signal_group_to_com_resource_mappings: (
        SystemMapping.SystemSignalGroupToComResourceMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "SYSTEM-SIGNAL-GROUP-TO-COM-RESOURCE-MAPPINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    system_signal_to_com_resource_mappings: (
        SystemMapping.SystemSignalToComResourceMappings | None
    ) = field(
        default=None,
        metadata={
            "name": "SYSTEM-SIGNAL-TO-COM-RESOURCE-MAPPINGS",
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
    class AppOsTaskProxyToEcuTaskProxyMappings:
        app_os_task_proxy_to_ecu_task_proxy_mapping: list[
            AppOsTaskProxyToEcuTaskProxyMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "APP-OS-TASK-PROXY-TO-ECU-TASK-PROXY-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ApplicationPartitionToEcuPartitionMappings:
        application_partition_to_ecu_partition_mapping: list[
            ApplicationPartitionToEcuPartitionMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "APPLICATION-PARTITION-TO-ECU-PARTITION-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ComManagementMappings:
        com_management_mapping: list[ComManagementMapping] = field(
            default_factory=list,
            metadata={
                "name": "COM-MANAGEMENT-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class CryptoServiceMappings:
        sec_oc_crypto_service_mapping_or_tls_crypto_service_mapping: list[
            SecOcCryptoServiceMapping | TlsCryptoServiceMapping
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "SEC-OC-CRYPTO-SERVICE-MAPPING",
                        "type": SecOcCryptoServiceMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TLS-CRYPTO-SERVICE-MAPPING",
                        "type": TlsCryptoServiceMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class CyclicHandlingComDataToOsTaskProxyMappings:
        cyclic_handling_com_data_to_os_task_proxy_mapping: list[
            CyclicHandlingComDataToOsTaskProxyMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "CYCLIC-HANDLING-COM-DATA-TO-OS-TASK-PROXY-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class DataMappings:
        choice: list[
            ClientServerToSignalGroupMapping
            | ClientServerToSignalMapping
            | SenderReceiverCompositeElementToSignalMapping
            | SenderReceiverToSignalGroupMapping
            | SenderReceiverToSignalMapping
            | TriggerToSignalMapping
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING",
                        "type": ClientServerToSignalGroupMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CLIENT-SERVER-TO-SIGNAL-MAPPING",
                        "type": ClientServerToSignalMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SENDER-RECEIVER-COMPOSITE-ELEMENT-TO-SIGNAL-MAPPING",
                        "type": SenderReceiverCompositeElementToSignalMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING",
                        "type": SenderReceiverToSignalGroupMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SENDER-RECEIVER-TO-SIGNAL-MAPPING",
                        "type": SenderReceiverToSignalMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TRIGGER-TO-SIGNAL-MAPPING",
                        "type": TriggerToSignalMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class DdsISignalToTopicMappings:
        dds_cp_i_signal_to_dds_topic_mapping: list[
            DdsCpISignalToDdsTopicMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "DDS-CP-I-SIGNAL-TO-DDS-TOPIC-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class EcuPartitionToCoreMappings:
        ecu_partition_to_core_mapping: list[EcuPartitionToCoreMapping] = field(
            default_factory=list,
            metadata={
                "name": "ECU-PARTITION-TO-CORE-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class EcuResourceMappings:
        ecu_mapping: list[EcuMapping] = field(
            default_factory=list,
            metadata={
                "name": "ECU-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class J1939ControllerApplicationToJ1939NmNodeMappings:
        j_1939_controller_application_to_j_1939_nm_node_mapping: list[
            J1939ControllerApplicationToJ1939NmNodeMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "J-1939-CONTROLLER-APPLICATION-TO-J-1939-NM-NODE-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class J1939ControllerApplicationToJ1939NodeMappings:
        j_1939_controller_application_to_j_1939_node_mapping: list[
            J1939ControllerApplicationToJ1939NodeMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "J-1939-CONTROLLER-APPLICATION-TO-J-1939-NODE-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class MappingConstraints:
        component_clustering_or_component_separation_or_swc_to_ecu_mapping_constraint: list[
            ComponentClustering
            | ComponentSeparation
            | SwcToEcuMappingConstraint
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "COMPONENT-CLUSTERING",
                        "type": ComponentClustering,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COMPONENT-SEPARATION",
                        "type": ComponentSeparation,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SWC-TO-ECU-MAPPING-CONSTRAINT",
                        "type": SwcToEcuMappingConstraint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class PncMappings:
        pnc_mapping: list[PncMapping] = field(
            default_factory=list,
            metadata={
                "name": "PNC-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class PortElementToComResourceMappings:
        port_element_to_communication_resource_mapping: list[
            PortElementToCommunicationResourceMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "PORT-ELEMENT-TO-COMMUNICATION-RESOURCE-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ResourceEstimations:
        ecu_resource_estimation: list[EcuResourceEstimation] = field(
            default_factory=list,
            metadata={
                "name": "ECU-RESOURCE-ESTIMATION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ResourceToApplicationPartitionMappings:
        cp_software_cluster_resource_to_application_partition_mapping: list[
            CpSoftwareClusterResourceToApplicationPartitionMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "CP-SOFTWARE-CLUSTER-RESOURCE-TO-APPLICATION-PARTITION-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class RteEventSeparations:
        rte_event_in_system_separation: list[RteEventInSystemSeparation] = (
            field(
                default_factory=list,
                metadata={
                    "name": "RTE-EVENT-IN-SYSTEM-SEPARATION",
                    "type": "Element",
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            )
        )

    @dataclass(kw_only=True)
    class RteEventToOsTaskProxyMappings:
        rte_event_in_system_to_os_task_proxy_mapping: list[
            RteEventInSystemToOsTaskProxyMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "RTE-EVENT-IN-SYSTEM-TO-OS-TASK-PROXY-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class SignalPathConstraints:
        choice: list[
            CommonSignalPath
            | ForbiddenSignalPath
            | PermissibleSignalPath
            | SeparateSignalPath
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "COMMON-SIGNAL-PATH",
                        "type": CommonSignalPath,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FORBIDDEN-SIGNAL-PATH",
                        "type": ForbiddenSignalPath,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PERMISSIBLE-SIGNAL-PATH",
                        "type": PermissibleSignalPath,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SEPARATE-SIGNAL-PATH",
                        "type": SeparateSignalPath,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class SoftwareClusterToApplicationPartitionMappings:
        cp_software_cluster_to_application_partition_mapping: list[
            CpSoftwareClusterToApplicationPartitionMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "CP-SOFTWARE-CLUSTER-TO-APPLICATION-PARTITION-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class SoftwareClusterToResourceMappings:
        cp_software_cluster_to_resource_mapping: list[
            CpSoftwareClusterToResourceMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "CP-SOFTWARE-CLUSTER-TO-RESOURCE-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class SwClusterMappings:
        cp_software_cluster_to_ecu_instance_mapping: list[
            CpSoftwareClusterToEcuInstanceMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "CP-SOFTWARE-CLUSTER-TO-ECU-INSTANCE-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class SwImplMappings:
        swc_to_impl_mapping: list[SwcToImplMapping] = field(
            default_factory=list,
            metadata={
                "name": "SWC-TO-IMPL-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class SwMappings:
        swc_to_ecu_mapping: list[SwcToEcuMapping] = field(
            default_factory=list,
            metadata={
                "name": "SWC-TO-ECU-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class SwcToApplicationPartitionMappings:
        swc_to_application_partition_mapping: list[
            SwcToApplicationPartitionMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "SWC-TO-APPLICATION-PARTITION-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class SystemSignalGroupToComResourceMappings:
        system_signal_group_to_communication_resource_mapping: list[
            SystemSignalGroupToCommunicationResourceMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "SYSTEM-SIGNAL-GROUP-TO-COMMUNICATION-RESOURCE-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class SystemSignalToComResourceMappings:
        system_signal_to_communication_resource_mapping: list[
            SystemSignalToCommunicationResourceMapping
        ] = field(
            default_factory=list,
            metadata={
                "name": "SYSTEM-SIGNAL-TO-COMMUNICATION-RESOURCE-MAPPING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
