from __future__ import annotations

from dataclasses import dataclass, field

from .acl_object_set import AclObjectSet
from .acl_operation import AclOperation
from .acl_permission import AclPermission
from .acl_role import AclRole
from .adaptive_application_sw_component_type import (
    AdaptiveApplicationSwComponentType,
)
from .adaptive_firewall_to_port_prototype_mapping import (
    AdaptiveFirewallToPortPrototypeMapping,
)
from .admin_data import (
    AdminData,
    Annotation,
    DocumentationBlock,
    VariationPoint,
)
from .alias_name_set import AliasNameSet
from .allocator import Allocator
from .ap_application_error import ApApplicationError
from .ap_application_error_domain import ApApplicationErrorDomain
from .ap_application_error_set import ApApplicationErrorSet
from .apmc_definition_collection import ApmcDefinitionCollection
from .apmc_functional_cluster_def import ApmcFunctionalClusterDef
from .apmc_functional_cluster_value import ApmcFunctionalClusterValue
from .apmc_value_collection import ApmcValueCollection
from .applicability_info_set import ApplicabilityInfoSet
from .application_array_data_type import ApplicationArrayDataType
from .application_assoc_map_data_type import ApplicationAssocMapDataType
from .application_deferred_data_type import ApplicationDeferredDataType
from .application_interface import ApplicationInterface
from .application_partition import ApplicationPartition
from .application_primitive_data_type import ApplicationPrimitiveDataType
from .application_record_data_type import ApplicationRecordDataType
from .application_sw_component_type import ApplicationSwComponentType
from .artifact_checksum_to_crypto_provider_mapping import (
    ArtifactChecksumToCryptoProviderMapping,
)
from .blueprint_mapping_set import BlueprintMappingSet
from .blueprint_policy_list import BlueprintPolicyList
from .blueprint_policy_not_modifiable import BlueprintPolicyNotModifiable
from .blueprint_policy_single import BlueprintPolicySingle
from .bsw_composition_timing import BswCompositionTiming
from .bsw_entry_relationship_set import BswEntryRelationshipSet
from .bsw_implementation import BswImplementation
from .bsw_module_description import BswModuleDescription
from .bsw_module_entry import BswModuleEntry
from .bsw_module_timing import BswModuleTiming
from .build_action_manifest import BuildActionManifest
from .bus_mirror_channel_mapping_can import BusMirrorChannelMappingCan
from .bus_mirror_channel_mapping_flexray import BusMirrorChannelMappingFlexray
from .bus_mirror_channel_mapping_ip import BusMirrorChannelMappingIp
from .bus_mirror_channel_mapping_user_defined import (
    BusMirrorChannelMappingUserDefined,
)
from .calibration_parameter_value_set import CalibrationParameterValueSet
from .can_cluster import CanCluster
from .can_frame import CanFrame
from .can_sec_connectivity_association import CanSecConnectivityAssociation
from .can_tp_config import CanTpConfig
from .can_xl_props import CanXlProps
from .category_string import CategoryString
from .client_id_definition_set import ClientIdDefinitionSet
from .client_server_interface import ClientServerInterface
from .client_server_interface_to_bsw_module_entry_blueprint_mapping import (
    ClientServerInterfaceToBswModuleEntryBlueprintMapping,
)
from .collection import Collection
from .com_certificate_to_crypto_certificate_mapping import (
    ComCertificateToCryptoCertificateMapping,
)
from .com_event_grant import ComEventGrant
from .com_event_grant_design import ComEventGrantDesign
from .com_field_grant import ComFieldGrant
from .com_field_grant_design import ComFieldGrantDesign
from .com_find_service_grant import ComFindServiceGrant
from .com_find_service_grant_design import ComFindServiceGrantDesign
from .com_key_to_crypto_key_slot_mapping import ComKeyToCryptoKeySlotMapping
from .com_method_grant import ComMethodGrant
from .com_method_grant_design import ComMethodGrantDesign
from .com_offer_service_grant import ComOfferServiceGrant
from .com_offer_service_grant_design import ComOfferServiceGrantDesign
from .com_sec_oc_to_crypto_key_slot_mapping import (
    ComSecOcToCryptoKeySlotMapping,
)
from .com_trigger_grant import ComTriggerGrant
from .com_trigger_grant_design import ComTriggerGrantDesign
from .complex_device_driver_sw_component_type import (
    ComplexDeviceDriverSwComponentType,
)
from .composition_p_port_to_executable_p_port_mapping import (
    CompositionPPortToExecutablePPortMapping,
)
from .composition_r_port_to_executable_r_port_mapping import (
    CompositionRPortToExecutableRPortMapping,
)
from .composition_sw_component_type import CompositionSwComponentType
from .compu_method import CompuMethod
from .consistency_needs_blueprint_set import ConsistencyNeedsBlueprintSet
from .constant_specification import ConstantSpecification
from .constant_specification_mapping_set import ConstantSpecificationMappingSet
from .consumed_provided_service_instance_group import (
    ConsumedProvidedServiceInstanceGroup,
)
from .container_i_pdu import ContainerIPdu
from .coupling_element import CouplingElement
from .cp_software_cluster import CpSoftwareCluster
from .cp_software_cluster_binary_manifest_descriptor import (
    CpSoftwareClusterBinaryManifestDescriptor,
)
from .cp_software_cluster_mapping_set import CpSoftwareClusterMappingSet
from .cp_software_cluster_resource_pool import CpSoftwareClusterResourcePool
from .cp_sw_cluster_resource_to_diag_data_elem_mapping import (
    CpSwClusterResourceToDiagDataElemMapping,
)
from .cp_sw_cluster_resource_to_diag_function_id_mapping import (
    CpSwClusterResourceToDiagFunctionIdMapping,
)
from .cp_sw_cluster_to_diag_event_mapping import CpSwClusterToDiagEventMapping
from .cp_sw_cluster_to_diag_routine_subfunction_mapping import (
    CpSwClusterToDiagRoutineSubfunctionMapping,
)
from .crypto_certificate_group_interface import CryptoCertificateGroupInterface
from .crypto_certificate_group_to_port_prototype_mapping import (
    CryptoCertificateGroupToPortPrototypeMapping,
)
from .crypto_certificate_interface import CryptoCertificateInterface
from .crypto_certificate_to_port_prototype_mapping import (
    CryptoCertificateToPortPrototypeMapping,
)
from .crypto_elliptic_curve_props import CryptoEllipticCurveProps
from .crypto_key_slot_client_interface import CryptoKeySlotClientInterface
from .crypto_key_slot_interface import CryptoKeySlotInterface
from .crypto_key_slot_to_client_port_prototype_mapping import (
    CryptoKeySlotToClientPortPrototypeMapping,
)
from .crypto_key_slot_to_port_prototype_mapping import (
    CryptoKeySlotToPortPrototypeMapping,
)
from .crypto_key_slot_usage_design_mapping import (
    CryptoKeySlotUsageDesignMapping,
)
from .crypto_key_slot_user_design import CryptoKeySlotUserDesign
from .crypto_key_slot_user_design_mapping import CryptoKeySlotUserDesignMapping
from .crypto_provider_interface import CryptoProviderInterface
from .crypto_provider_to_port_prototype_mapping import (
    CryptoProviderToPortPrototypeMapping,
)
from .crypto_service_certificate import CryptoServiceCertificate
from .crypto_service_key import CryptoServiceKey
from .crypto_service_primitive import CryptoServicePrimitive
from .crypto_service_queue import CryptoServiceQueue
from .crypto_signature_scheme import CryptoSignatureScheme
from .crypto_trust_master_interface import CryptoTrustMasterInterface
from .custom_cpp_implementation_data_type import (
    CustomCppImplementationDataType,
)
from .data_constr import DataConstr
from .data_exchange_point import DataExchangePoint
from .data_transformation_set import DataTransformationSet
from .data_type_mapping_set import DataTypeMappingSet
from .dcm_i_pdu import DcmIPdu
from .dds_cp_config import DdsCpConfig
from .dds_provided_service_instance import DdsProvidedServiceInstance
from .dds_required_service_instance import DdsRequiredServiceInstance
from .dds_secure_com_props import DdsSecureComProps
from .dds_secure_governance import DdsSecureGovernance
from .dds_service_instance_to_machine_mapping import (
    DdsServiceInstanceToMachineMapping,
)
from .dds_service_interface_deployment import DdsServiceInterfaceDeployment
from .dds_topic_access_rule import DdsTopicAccessRule
from .diagnostic_access_permission import DiagnosticAccessPermission
from .diagnostic_aging import DiagnosticAging
from .diagnostic_auth_role import DiagnosticAuthRole
from .diagnostic_auth_transmit_certificate import (
    DiagnosticAuthTransmitCertificate,
)
from .diagnostic_auth_transmit_certificate_mapping import (
    DiagnosticAuthTransmitCertificateMapping,
)
from .diagnostic_authentication_class import DiagnosticAuthenticationClass
from .diagnostic_authentication_configuration import (
    DiagnosticAuthenticationConfiguration,
)
from .diagnostic_authentication_interface import (
    DiagnosticAuthenticationInterface,
)
from .diagnostic_authentication_port_mapping import (
    DiagnosticAuthenticationPortMapping,
)
from .diagnostic_clear_condition import DiagnosticClearCondition
from .diagnostic_clear_condition_group import DiagnosticClearConditionGroup
from .diagnostic_clear_condition_port_mapping import (
    DiagnosticClearConditionPortMapping,
)
from .diagnostic_clear_diagnostic_information import (
    DiagnosticClearDiagnosticInformation,
)
from .diagnostic_clear_diagnostic_information_class import (
    DiagnosticClearDiagnosticInformationClass,
)
from .diagnostic_clear_reset_emission_related_info import (
    DiagnosticClearResetEmissionRelatedInfo,
)
from .diagnostic_clear_reset_emission_related_info_class import (
    DiagnosticClearResetEmissionRelatedInfoClass,
)
from .diagnostic_com_control import DiagnosticComControl
from .diagnostic_com_control_class import DiagnosticComControlClass
from .diagnostic_com_control_interface import DiagnosticComControlInterface
from .diagnostic_condition_interface import DiagnosticConditionInterface
from .diagnostic_connection import DiagnosticConnection
from .diagnostic_contribution_set import DiagnosticContributionSet
from .diagnostic_control_dtc_setting import DiagnosticControlDtcSetting
from .diagnostic_control_dtc_setting_class import (
    DiagnosticControlDtcSettingClass,
)
from .diagnostic_custom_service_class import DiagnosticCustomServiceClass
from .diagnostic_custom_service_instance import DiagnosticCustomServiceInstance
from .diagnostic_data_element_interface import DiagnosticDataElementInterface
from .diagnostic_data_identifier import DiagnosticDataIdentifier
from .diagnostic_data_identifier_generic_interface import (
    DiagnosticDataIdentifierGenericInterface,
)
from .diagnostic_data_identifier_interface import (
    DiagnosticDataIdentifierInterface,
)
from .diagnostic_data_identifier_set import DiagnosticDataIdentifierSet
from .diagnostic_data_port_mapping import DiagnosticDataPortMapping
from .diagnostic_data_transfer import DiagnosticDataTransfer
from .diagnostic_data_transfer_class import DiagnosticDataTransferClass
from .diagnostic_de_authentication import DiagnosticDeAuthentication
from .diagnostic_dem_provided_data_mapping import (
    DiagnosticDemProvidedDataMapping,
)
from .diagnostic_do_ip_activation_line_interface import (
    DiagnosticDoIpActivationLineInterface,
)
from .diagnostic_do_ip_activation_line_port_mapping import (
    DiagnosticDoIpActivationLinePortMapping,
)
from .diagnostic_do_ip_custom_payload_rx_interface import (
    DiagnosticDoIpCustomPayloadRxInterface,
)
from .diagnostic_do_ip_custom_payload_rx_port_mapping import (
    DiagnosticDoIpCustomPayloadRxPortMapping,
)
from .diagnostic_do_ip_custom_payload_tx_interface import (
    DiagnosticDoIpCustomPayloadTxInterface,
)
from .diagnostic_do_ip_custom_payload_tx_port_mapping import (
    DiagnosticDoIpCustomPayloadTxPortMapping,
)
from .diagnostic_do_ip_entity_identification_interface import (
    DiagnosticDoIpEntityIdentificationInterface,
)
from .diagnostic_do_ip_entity_identification_port_mapping import (
    DiagnosticDoIpEntityIdentificationPortMapping,
)
from .diagnostic_do_ip_group_identification_interface import (
    DiagnosticDoIpGroupIdentificationInterface,
)
from .diagnostic_do_ip_group_identification_port_mapping import (
    DiagnosticDoIpGroupIdentificationPortMapping,
)
from .diagnostic_do_ip_power_mode_interface import (
    DiagnosticDoIpPowerModeInterface,
)
from .diagnostic_do_ip_power_mode_port_mapping import (
    DiagnosticDoIpPowerModePortMapping,
)
from .diagnostic_do_ip_trigger_vehicle_announcement_interface import (
    DiagnosticDoIpTriggerVehicleAnnouncementInterface,
)
from .diagnostic_do_ip_trigger_vehicle_announcement_port_mapping import (
    DiagnosticDoIpTriggerVehicleAnnouncementPortMapping,
)
from .diagnostic_download_interface import DiagnosticDownloadInterface
from .diagnostic_dtc_information_interface import (
    DiagnosticDtcInformationInterface,
)
from .diagnostic_dynamic_data_identifier import DiagnosticDynamicDataIdentifier
from .diagnostic_dynamically_define_data_identifier import (
    DiagnosticDynamicallyDefineDataIdentifier,
)
from .diagnostic_dynamically_define_data_identifier_class import (
    DiagnosticDynamicallyDefineDataIdentifierClass,
)
from .diagnostic_ecu_instance_props import DiagnosticEcuInstanceProps
from .diagnostic_ecu_reset import DiagnosticEcuReset
from .diagnostic_ecu_reset_class import DiagnosticEcuResetClass
from .diagnostic_ecu_reset_interface import DiagnosticEcuResetInterface
from .diagnostic_edr_data_provider_mapping import (
    DiagnosticEdrDataProviderMapping,
)
from .diagnostic_edr_sender_port_mapping import DiagnosticEdrSenderPortMapping
from .diagnostic_edr_server_port_mapping import DiagnosticEdrServerPortMapping
from .diagnostic_enable_condition import DiagnosticEnableCondition
from .diagnostic_enable_condition_group import DiagnosticEnableConditionGroup
from .diagnostic_enable_condition_port_mapping import (
    DiagnosticEnableConditionPortMapping,
)
from .diagnostic_environmental_condition import (
    DiagnosticEnvironmentalCondition,
)
from .diagnostic_event import DiagnosticEvent
from .diagnostic_event_interface import DiagnosticEventInterface
from .diagnostic_event_port_mapping import DiagnosticEventPortMapping
from .diagnostic_event_to_debounce_algorithm_mapping import (
    DiagnosticEventToDebounceAlgorithmMapping,
)
from .diagnostic_event_to_enable_condition_group_mapping import (
    DiagnosticEventToEnableConditionGroupMapping,
)
from .diagnostic_event_to_operation_cycle_mapping import (
    DiagnosticEventToOperationCycleMapping,
)
from .diagnostic_event_to_security_event_mapping import (
    DiagnosticEventToSecurityEventMapping,
)
from .diagnostic_event_to_storage_condition_group_mapping import (
    DiagnosticEventToStorageConditionGroupMapping,
)
from .diagnostic_event_to_trouble_code_j_1939_mapping import (
    DiagnosticEventToTroubleCodeJ1939Mapping,
)
from .diagnostic_event_to_trouble_code_uds_mapping import (
    DiagnosticEventToTroubleCodeUdsMapping,
)
from .diagnostic_extended_data_record import DiagnosticExtendedDataRecord
from .diagnostic_extended_data_record_client_port_mapping import (
    DiagnosticExtendedDataRecordClientPortMapping,
)
from .diagnostic_extended_data_record_interface import (
    DiagnosticExtendedDataRecordInterface,
)
from .diagnostic_external_authentication_interface import (
    DiagnosticExternalAuthenticationInterface,
)
from .diagnostic_external_authentication_port_mapping import (
    DiagnosticExternalAuthenticationPortMapping,
)
from .diagnostic_fim_alias_event import DiagnosticFimAliasEvent
from .diagnostic_fim_alias_event_group import DiagnosticFimAliasEventGroup
from .diagnostic_fim_alias_event_group_mapping import (
    DiagnosticFimAliasEventGroupMapping,
)
from .diagnostic_fim_alias_event_mapping import DiagnosticFimAliasEventMapping
from .diagnostic_fim_event_group import DiagnosticFimEventGroup
from .diagnostic_fim_function_mapping import DiagnosticFimFunctionMapping
from .diagnostic_freeze_frame import DiagnosticFreezeFrame
from .diagnostic_function_identifier import DiagnosticFunctionIdentifier
from .diagnostic_function_identifier_inhibit import (
    DiagnosticFunctionIdentifierInhibit,
)
from .diagnostic_generic_uds_interface import DiagnosticGenericUdsInterface
from .diagnostic_indicator import DiagnosticIndicator
from .diagnostic_indicator_interface import DiagnosticIndicatorInterface
from .diagnostic_indicator_port_mapping import DiagnosticIndicatorPortMapping
from .diagnostic_info_type import DiagnosticInfoType
from .diagnostic_inhibit_source_event_mapping import (
    DiagnosticInhibitSourceEventMapping,
)
from .diagnostic_input_output_control_generic_interface import (
    DiagnosticInputOutputControlGenericInterface,
)
from .diagnostic_input_output_control_interface import (
    DiagnosticInputOutputControlInterface,
)
from .diagnostic_input_output_control_port_mapping import (
    DiagnosticInputOutputControlPortMapping,
)
from .diagnostic_io_control import DiagnosticIoControl
from .diagnostic_io_control_class import DiagnosticIoControlClass
from .diagnostic_iumpr import DiagnosticIumpr
from .diagnostic_iumpr_denominator_group import DiagnosticIumprDenominatorGroup
from .diagnostic_iumpr_group import DiagnosticIumprGroup
from .diagnostic_iumpr_to_function_identifier_mapping import (
    DiagnosticIumprToFunctionIdentifierMapping,
)
from .diagnostic_j_1939_expanded_freeze_frame import (
    DiagnosticJ1939ExpandedFreezeFrame,
)
from .diagnostic_j_1939_freeze_frame import DiagnosticJ1939FreezeFrame
from .diagnostic_j_1939_node import DiagnosticJ1939Node
from .diagnostic_j_1939_spn import DiagnosticJ1939Spn
from .diagnostic_j_1939_spn_mapping import DiagnosticJ1939SpnMapping
from .diagnostic_j_1939_sw_mapping import DiagnosticJ1939SwMapping
from .diagnostic_master_to_slave_event_mapping import (
    DiagnosticMasterToSlaveEventMapping,
)
from .diagnostic_master_to_slave_event_mapping_set import (
    DiagnosticMasterToSlaveEventMappingSet,
)
from .diagnostic_measurement_identifier import DiagnosticMeasurementIdentifier
from .diagnostic_memory_destination_mirror import (
    DiagnosticMemoryDestinationMirror,
)
from .diagnostic_memory_destination_port_mapping import (
    DiagnosticMemoryDestinationPortMapping,
)
from .diagnostic_memory_destination_primary import (
    DiagnosticMemoryDestinationPrimary,
)
from .diagnostic_memory_destination_user_defined import (
    DiagnosticMemoryDestinationUserDefined,
)
from .diagnostic_memory_identifier import DiagnosticMemoryIdentifier
from .diagnostic_monitor_interface import DiagnosticMonitorInterface
from .diagnostic_monitor_port_mapping import DiagnosticMonitorPortMapping
from .diagnostic_multiple_condition_interface import (
    DiagnosticMultipleConditionInterface,
)
from .diagnostic_multiple_condition_port_mapping import (
    DiagnosticMultipleConditionPortMapping,
)
from .diagnostic_multiple_event_interface import (
    DiagnosticMultipleEventInterface,
)
from .diagnostic_multiple_event_port_mapping import (
    DiagnosticMultipleEventPortMapping,
)
from .diagnostic_multiple_monitor_interface import (
    DiagnosticMultipleMonitorInterface,
)
from .diagnostic_multiple_monitor_port_mapping import (
    DiagnosticMultipleMonitorPortMapping,
)
from .diagnostic_operation_cycle import DiagnosticOperationCycle
from .diagnostic_operation_cycle_interface import (
    DiagnosticOperationCycleInterface,
)
from .diagnostic_operation_cycle_port_mapping import (
    DiagnosticOperationCyclePortMapping,
)
from .diagnostic_parameter_identifier import DiagnosticParameterIdentifier
from .diagnostic_powertrain_freeze_frame import DiagnosticPowertrainFreezeFrame
from .diagnostic_proof_of_ownership import DiagnosticProofOfOwnership
from .diagnostic_protocol import DiagnosticProtocol
from .diagnostic_provided_data_mapping import DiagnosticProvidedDataMapping
from .diagnostic_read_data_by_identifier import DiagnosticReadDataByIdentifier
from .diagnostic_read_data_by_identifier_class import (
    DiagnosticReadDataByIdentifierClass,
)
from .diagnostic_read_data_by_periodic_id import DiagnosticReadDataByPeriodicId
from .diagnostic_read_data_by_periodic_id_class import (
    DiagnosticReadDataByPeriodicIdClass,
)
from .diagnostic_read_dtc_information import DiagnosticReadDtcInformation
from .diagnostic_read_dtc_information_class import (
    DiagnosticReadDtcInformationClass,
)
from .diagnostic_read_memory_by_address import DiagnosticReadMemoryByAddress
from .diagnostic_read_memory_by_address_class import (
    DiagnosticReadMemoryByAddressClass,
)
from .diagnostic_read_scaling_data_by_identifier import (
    DiagnosticReadScalingDataByIdentifier,
)
from .diagnostic_read_scaling_data_by_identifier_class import (
    DiagnosticReadScalingDataByIdentifierClass,
)
from .diagnostic_request_control_of_on_board_device import (
    DiagnosticRequestControlOfOnBoardDevice,
)
from .diagnostic_request_control_of_on_board_device_class import (
    DiagnosticRequestControlOfOnBoardDeviceClass,
)
from .diagnostic_request_current_powertrain_data import (
    DiagnosticRequestCurrentPowertrainData,
)
from .diagnostic_request_current_powertrain_data_class import (
    DiagnosticRequestCurrentPowertrainDataClass,
)
from .diagnostic_request_download import DiagnosticRequestDownload
from .diagnostic_request_download_class import DiagnosticRequestDownloadClass
from .diagnostic_request_emission_related_dtc import (
    DiagnosticRequestEmissionRelatedDtc,
)
from .diagnostic_request_emission_related_dtc_class import (
    DiagnosticRequestEmissionRelatedDtcClass,
)
from .diagnostic_request_emission_related_dtc_permanent_status import (
    DiagnosticRequestEmissionRelatedDtcPermanentStatus,
)
from .diagnostic_request_emission_related_dtc_permanent_status_class import (
    DiagnosticRequestEmissionRelatedDtcPermanentStatusClass,
)
from .diagnostic_request_file_transfer import DiagnosticRequestFileTransfer
from .diagnostic_request_file_transfer_class import (
    DiagnosticRequestFileTransferClass,
)
from .diagnostic_request_file_transfer_interface import (
    DiagnosticRequestFileTransferInterface,
)
from .diagnostic_request_on_board_monitoring_test_results import (
    DiagnosticRequestOnBoardMonitoringTestResults,
)
from .diagnostic_request_on_board_monitoring_test_results_class import (
    DiagnosticRequestOnBoardMonitoringTestResultsClass,
)
from .diagnostic_request_powertrain_freeze_frame_data import (
    DiagnosticRequestPowertrainFreezeFrameData,
)
from .diagnostic_request_powertrain_freeze_frame_data_class import (
    DiagnosticRequestPowertrainFreezeFrameDataClass,
)
from .diagnostic_request_upload import DiagnosticRequestUpload
from .diagnostic_request_upload_class import DiagnosticRequestUploadClass
from .diagnostic_request_vehicle_info import DiagnosticRequestVehicleInfo
from .diagnostic_request_vehicle_info_class import (
    DiagnosticRequestVehicleInfoClass,
)
from .diagnostic_response_on_event import DiagnosticResponseOnEvent
from .diagnostic_response_on_event_class import DiagnosticResponseOnEventClass
from .diagnostic_routine import DiagnosticRoutine
from .diagnostic_routine_control import DiagnosticRoutineControl
from .diagnostic_routine_control_class import DiagnosticRoutineControlClass
from .diagnostic_routine_generic_interface import (
    DiagnosticRoutineGenericInterface,
)
from .diagnostic_routine_interface import DiagnosticRoutineInterface
from .diagnostic_secure_coding_mapping import DiagnosticSecureCodingMapping
from .diagnostic_security_access import DiagnosticSecurityAccess
from .diagnostic_security_access_class import DiagnosticSecurityAccessClass
from .diagnostic_security_event_reporting_mode_mapping import (
    DiagnosticSecurityEventReportingModeMapping,
)
from .diagnostic_security_level import DiagnosticSecurityLevel
from .diagnostic_security_level_interface import (
    DiagnosticSecurityLevelInterface,
)
from .diagnostic_security_level_port_mapping import (
    DiagnosticSecurityLevelPortMapping,
)
from .diagnostic_service_data_mapping import DiagnosticServiceDataMapping
from .diagnostic_service_generic_mapping import DiagnosticServiceGenericMapping
from .diagnostic_service_sw_mapping import DiagnosticServiceSwMapping
from .diagnostic_service_table import DiagnosticServiceTable
from .diagnostic_service_validation_interface import (
    DiagnosticServiceValidationInterface,
)
from .diagnostic_service_validation_mapping import (
    DiagnosticServiceValidationMapping,
)
from .diagnostic_session import DiagnosticSession
from .diagnostic_session_control import DiagnosticSessionControl
from .diagnostic_session_control_class import DiagnosticSessionControlClass
from .diagnostic_sovd_authorization_interface import (
    DiagnosticSovdAuthorizationInterface,
)
from .diagnostic_sovd_authorization_port_mapping import (
    DiagnosticSovdAuthorizationPortMapping,
)
from .diagnostic_sovd_bulk_data import DiagnosticSovdBulkData
from .diagnostic_sovd_bulk_data_interface import (
    DiagnosticSovdBulkDataInterface,
)
from .diagnostic_sovd_bulk_data_port_mapping import (
    DiagnosticSovdBulkDataPortMapping,
)
from .diagnostic_sovd_config_content_mapping import (
    DiagnosticSovdConfigContentMapping,
)
from .diagnostic_sovd_configuration_bulk_data import (
    DiagnosticSovdConfigurationBulkData,
)
from .diagnostic_sovd_configuration_data_identifier_mapping import (
    DiagnosticSovdConfigurationDataIdentifierMapping,
)
from .diagnostic_sovd_configuration_interface import (
    DiagnosticSovdConfigurationInterface,
)
from .diagnostic_sovd_configuration_parameter import (
    DiagnosticSovdConfigurationParameter,
)
from .diagnostic_sovd_configuration_port_mapping import (
    DiagnosticSovdConfigurationPortMapping,
)
from .diagnostic_sovd_content import DiagnosticSovdContent
from .diagnostic_sovd_content_element_interface import (
    DiagnosticSovdContentElementInterface,
)
from .diagnostic_sovd_content_group import DiagnosticSovdContentGroup
from .diagnostic_sovd_content_interface import DiagnosticSovdContentInterface
from .diagnostic_sovd_content_port_mapping import (
    DiagnosticSovdContentPortMapping,
)
from .diagnostic_sovd_data import DiagnosticSovdData
from .diagnostic_sovd_data_category import DiagnosticSovdDataCategory
from .diagnostic_sovd_fault_memory_access import (
    DiagnosticSovdFaultMemoryAccess,
)
from .diagnostic_sovd_group import DiagnosticSovdGroup
from .diagnostic_sovd_lock import DiagnosticSovdLock
from .diagnostic_sovd_log import DiagnosticSovdLog
from .diagnostic_sovd_method import DiagnosticSovdMethod
from .diagnostic_sovd_operation import DiagnosticSovdOperation
from .diagnostic_sovd_operation_interface import (
    DiagnosticSovdOperationInterface,
)
from .diagnostic_sovd_operation_port_mapping import (
    DiagnosticSovdOperationPortMapping,
)
from .diagnostic_sovd_proximity_challenge_interface import (
    DiagnosticSovdProximityChallengeInterface,
)
from .diagnostic_sovd_proximity_challenge_port_mapping import (
    DiagnosticSovdProximityChallengePortMapping,
)
from .diagnostic_sovd_service_validation_interface import (
    DiagnosticSovdServiceValidationInterface,
)
from .diagnostic_sovd_service_validation_port_mapping import (
    DiagnosticSovdServiceValidationPortMapping,
)
from .diagnostic_sovd_update import DiagnosticSovdUpdate
from .diagnostic_sovd_update_interface import DiagnosticSovdUpdateInterface
from .diagnostic_sovd_update_port_mapping import (
    DiagnosticSovdUpdatePortMapping,
)
from .diagnostic_storage_condition import DiagnosticStorageCondition
from .diagnostic_storage_condition_group import DiagnosticStorageConditionGroup
from .diagnostic_storage_condition_port_mapping import (
    DiagnosticStorageConditionPortMapping,
)
from .diagnostic_test_result import DiagnosticTestResult
from .diagnostic_test_routine_identifier import DiagnosticTestRoutineIdentifier
from .diagnostic_transfer_exit import DiagnosticTransferExit
from .diagnostic_transfer_exit_class import DiagnosticTransferExitClass
from .diagnostic_transmit_certificate_interface import (
    DiagnosticTransmitCertificateInterface,
)
from .diagnostic_trouble_code_group import DiagnosticTroubleCodeGroup
from .diagnostic_trouble_code_j_1939 import DiagnosticTroubleCodeJ1939
from .diagnostic_trouble_code_obd import DiagnosticTroubleCodeObd
from .diagnostic_trouble_code_props import DiagnosticTroubleCodeProps
from .diagnostic_trouble_code_uds import DiagnosticTroubleCodeUds
from .diagnostic_trouble_code_uds_to_clear_condition_group_mapping import (
    DiagnosticTroubleCodeUdsToClearConditionGroupMapping,
)
from .diagnostic_trouble_code_uds_to_trouble_code_obd_mapping import (
    DiagnosticTroubleCodeUdsToTroubleCodeObdMapping,
)
from .diagnostic_upload_interface import DiagnosticUploadInterface
from .diagnostic_verify_certificate_bidirectional import (
    DiagnosticVerifyCertificateBidirectional,
)
from .diagnostic_verify_certificate_unidirectional import (
    DiagnosticVerifyCertificateUnidirectional,
)
from .diagnostic_write_data_by_identifier import (
    DiagnosticWriteDataByIdentifier,
)
from .diagnostic_write_data_by_identifier_class import (
    DiagnosticWriteDataByIdentifierClass,
)
from .diagnostic_write_memory_by_address import DiagnosticWriteMemoryByAddress
from .diagnostic_write_memory_by_address_class import (
    DiagnosticWriteMemoryByAddressClass,
)
from .dlt_application_to_process_mapping import DltApplicationToProcessMapping
from .dlt_argument_props_set import DltArgumentPropsSet
from .dlt_context import DltContext
from .dlt_ecu import DltEcu
from .dlt_log_sink import DltLogSink
from .dlt_log_sink_to_port_prototype_mapping import (
    DltLogSinkToPortPrototypeMapping,
)
from .dlt_message_collection_set import DltMessageCollectionSet
from .do_ip_tp_config import DoIpTpConfig
from .documentation import Documentation
from .e_2_e_profile_compatibility_props import E2EProfileCompatibilityProps
from .e_2_e_profile_configuration_set import E2EProfileConfigurationSet
from .ecu_abstraction_sw_component_type import EcuAbstractionSwComponentType
from .ecu_instance import EcuInstance
from .ecu_timing import EcuTiming
from .ecuc_definition_collection import EcucDefinitionCollection
from .ecuc_destination_uri_def_set import EcucDestinationUriDefSet
from .ecuc_module_configuration_values import EcucModuleConfigurationValues
from .ecuc_module_def import EcucModuleDef
from .ecuc_value_collection import EcucValueCollection
from .end_to_end_protection_set import EndToEndProtectionSet
from .enumeration_mapping_table import EnumerationMappingTable
from .eth_ip_props import EthIpProps
from .eth_tcp_ip_icmp_props import EthTcpIpIcmpProps
from .eth_tcp_ip_props import EthTcpIpProps
from .eth_tp_config import EthTpConfig
from .ethernet_cluster import EthernetCluster
from .ethernet_frame import EthernetFrame
from .ethernet_raw_data_stream_client_mapping import (
    EthernetRawDataStreamClientMapping,
)
from .ethernet_raw_data_stream_grant import EthernetRawDataStreamGrant
from .ethernet_raw_data_stream_server_mapping import (
    EthernetRawDataStreamServerMapping,
)
from .ethernet_wakeup_sleep_on_dataline_config_set import (
    EthernetWakeupSleepOnDatalineConfigSet,
)
from .evaluated_variant_set import EvaluatedVariantSet
from .executable import Executable
from .firewall_rule import FirewallRule
from .firewall_state_switch_interface import FirewallStateSwitchInterface
from .flat_map import FlatMap
from .flexray_ar_tp_config import FlexrayArTpConfig
from .flexray_cluster import FlexrayCluster
from .flexray_frame import FlexrayFrame
from .flexray_tp_config import FlexrayTpConfig
from .fm_feature import FmFeature
from .fm_feature_map import FmFeatureMap
from .fm_feature_model import FmFeatureModel
from .fm_feature_selection_set import FmFeatureSelectionSet
from .function_group_port_mapping import FunctionGroupPortMapping
from .function_group_set import FunctionGroupSet
from .functional_cluster_interacts_with_diagnostic_event_mapping import (
    FunctionalClusterInteractsWithDiagnosticEventMapping,
)
from .functional_cluster_interacts_with_persistency_deployment_mapping import (
    FunctionalClusterInteractsWithPersistencyDeploymentMapping,
)
from .functional_cluster_to_dlt_log_sink_mapping import (
    FunctionalClusterToDltLogSinkMapping,
)
from .functional_cluster_to_security_event_definition_mapping import (
    FunctionalClusterToSecurityEventDefinitionMapping,
)
from .gateway import Gateway
from .general_purpose_connection import GeneralPurposeConnection
from .general_purpose_i_pdu import GeneralPurposeIPdu
from .general_purpose_pdu import GeneralPurposePdu
from .generic_ethernet_frame import GenericEthernetFrame
from .generic_tp_connection import GenericTpConnection
from .global_time_domain import GlobalTimeDomain
from .hw_category import HwCategory
from .hw_element import HwElement
from .hw_type import HwType
from .i_pv_6_ext_header_filter_set import IPv6ExtHeaderFilterSet
from .i_signal import ISignal
from .i_signal_group import ISignalGroup
from .i_signal_i_pdu import ISignalIPdu
from .i_signal_i_pdu_group import ISignalIPduGroup
from .i_signal_port_to_diagnostic_event_mapping import (
    ISignalPortToDiagnosticEventMapping,
)
from .identifier import Identifier
from .ids_design import IdsDesign
from .idsm_context_provider_interface import IdsmContextProviderInterface
from .idsm_context_provider_mapping import IdsmContextProviderMapping
from .idsm_instance import IdsmInstance
from .idsm_module_instantiation_to_crypto_key_slot_mapping import (
    IdsmModuleInstantiationToCryptoKeySlotMapping,
)
from .idsm_properties import IdsmProperties
from .idsm_qualified_event_receiver_interface import (
    IdsmQualifiedEventReceiverInterface,
)
from .idsm_qualified_event_receiver_mapping import (
    IdsmQualifiedEventReceiverMapping,
)
from .idsm_reporting_mode_provider_interface import (
    IdsmReportingModeProviderInterface,
)
from .idsm_reporting_mode_provider_mapping import (
    IdsmReportingModeProviderMapping,
)
from .idsm_timestamp_provider_interface import IdsmTimestampProviderInterface
from .idsm_timestamp_provider_mapping import IdsmTimestampProviderMapping
from .ieee_1722_acf_bus_part_raw_data_stream_consumer_mapping import (
    Ieee1722AcfBusPartRawDataStreamConsumerMapping,
)
from .ieee_1722_acf_bus_raw_data_stream_consumer_mapping import (
    Ieee1722AcfBusRawDataStreamConsumerMapping,
)
from .ieee_1722_raw_data_stream_consumer_interface import (
    Ieee1722RawDataStreamConsumerInterface,
)
from .ieee_1722_raw_data_stream_consumer_mapping import (
    Ieee1722RawDataStreamConsumerMapping,
)
from .ieee_1722_raw_data_stream_producer_interface import (
    Ieee1722RawDataStreamProducerInterface,
)
from .ieee_1722_raw_data_stream_producer_mapping import (
    Ieee1722RawDataStreamProducerMapping,
)
from .ieee_1722_tp_aaf_connection import Ieee1722TpAafConnection
from .ieee_1722_tp_acf_connection import Ieee1722TpAcfConnection
from .ieee_1722_tp_config import Ieee1722TpConfig
from .ieee_1722_tp_crf_connection import Ieee1722TpCrfConnection
from .ieee_1722_tp_ethernet_frame import Ieee1722TpEthernetFrame
from .ieee_1722_tp_iidc_connection import Ieee1722TpIidcConnection
from .ieee_1722_tp_rvf_connection import Ieee1722TpRvfConnection
from .implementation_data_type import ImplementationDataType
from .imposition_time_definition_group import ImpositionTimeDefinitionGroup
from .interface_mapping import InterfaceMapping
from .interpolation_routine_mapping_set import InterpolationRoutineMappingSet
from .ip_iam_remote_subject import IpIamRemoteSubject
from .ip_sec_config_props import IpSecConfigProps
from .ip_sec_iam_remote_subject import IpSecIamRemoteSubject
from .j_1939_cluster import J1939Cluster
from .j_1939_controller_application import J1939ControllerApplication
from .j_1939_dcm_i_pdu import J1939DcmIPdu
from .j_1939_protected_i_pdu import J1939ProtectedIPdu
from .j_1939_tp_config import J1939TpConfig
from .keyword_set import KeywordSet
from .life_cycle_info_set import LifeCycleInfoSet
from .life_cycle_state_definition_group import LifeCycleStateDefinitionGroup
from .lin_cluster import LinCluster
from .lin_event_triggered_frame import LinEventTriggeredFrame
from .lin_sporadic_frame import LinSporadicFrame
from .lin_tp_config import LinTpConfig
from .lin_unconditional_frame import LinUnconditionalFrame
from .log_and_trace_interface import LogAndTraceInterface
from .log_and_trace_message_collection_set import (
    LogAndTraceMessageCollectionSet,
)
from .lt_message_collection_to_port_prototype_mapping import (
    LtMessageCollectionToPortPrototypeMapping,
)
from .mac_sec_bypassed_communication import MacSecBypassedCommunication
from .mac_sec_connectivity_association import MacSecConnectivityAssociation
from .mac_sec_global_kay_props import MacSecGlobalKayProps
from .mac_sec_participant_set import MacSecParticipantSet
from .machine import Machine
from .machine_design import MachineDesign
from .mc_function import McFunction
from .mc_group import McGroup
from .message_to_bypass_can_sec_communication_mapping import (
    MessageToBypassCanSecCommunicationMapping,
)
from .message_to_can_sec_secure_channel_mapping import (
    MessageToCanSecSecureChannelMapping,
)
from .mode_declaration_group import ModeDeclarationGroup
from .mode_declaration_mapping_set import ModeDeclarationMappingSet
from .mode_switch_interface import ModeSwitchInterface
from .multi_language_overview_paragraph import MultiLanguageOverviewParagraph
from .multilanguage_long_name import MultilanguageLongName
from .multiplexed_i_pdu import MultiplexedIPdu
from .n_pdu import NPdu
from .network_handle_port_mapping import NetworkHandlePortMapping
from .network_management_port_interface import NetworkManagementPortInterface
from .nm_config import NmConfig
from .nm_handle_to_function_group_state_mapping import (
    NmHandleToFunctionGroupStateMapping,
)
from .nm_interacts_with_sm_mapping import NmInteractsWithSmMapping
from .nm_pdu import NmPdu
from .nv_block_sw_component_type import NvBlockSwComponentType
from .nv_data_interface import NvDataInterface
from .os_task_proxy import OsTaskProxy
from .parameter_interface import ParameterInterface
from .parameter_sw_component_type import ParameterSwComponentType
from .pdur_i_pdu_group import PdurIPduGroup
from .persistency_deployment_element_to_crypto_key_slot_mapping import (
    PersistencyDeploymentElementToCryptoKeySlotMapping,
)
from .persistency_deployment_to_crypto_key_slot_mapping import (
    PersistencyDeploymentToCryptoKeySlotMapping,
)
from .persistency_deployment_to_dlt_log_sink_mapping import (
    PersistencyDeploymentToDltLogSinkMapping,
)
from .persistency_file_storage import PersistencyFileStorage
from .persistency_file_storage_interface import PersistencyFileStorageInterface
from .persistency_key_value_storage import PersistencyKeyValueStorage
from .persistency_key_value_storage_interface import (
    PersistencyKeyValueStorageInterface,
)
from .persistency_port_prototype_to_file_storage_mapping import (
    PersistencyPortPrototypeToFileStorageMapping,
)
from .persistency_port_prototype_to_key_value_storage_mapping import (
    PersistencyPortPrototypeToKeyValueStorageMapping,
)
from .phm_contribution_to_machine_mapping import (
    PhmContributionToMachineMapping,
)
from .phm_health_channel_interface import PhmHealthChannelInterface
from .phm_health_channel_recovery_notification_interface import (
    PhmHealthChannelRecoveryNotificationInterface,
)
from .phm_recovery_action_interface import PhmRecoveryActionInterface
from .phm_supervised_entity_interface import PhmSupervisedEntityInterface
from .phm_supervision_recovery_notification_interface import (
    PhmSupervisionRecoveryNotificationInterface,
)
from .physical_dimension import PhysicalDimension
from .physical_dimension_mapping_set import PhysicalDimensionMappingSet
from .platform_health_management_contribution import (
    PlatformHealthManagementContribution,
)
from .platform_module_ethernet_endpoint_configuration import (
    PlatformModuleEthernetEndpointConfiguration,
)
from .port_interface_mapping_set import PortInterfaceMappingSet
from .port_interface_to_data_type_mapping import PortInterfaceToDataTypeMapping
from .port_prototype_blueprint import PortPrototypeBlueprint
from .posix_group import PosixGroup
from .posix_user import PosixUser
from .post_build_variant_criterion import PostBuildVariantCriterion
from .post_build_variant_criterion_value_set import (
    PostBuildVariantCriterionValueSet,
)
from .predefined_variant import PredefinedVariant
from .process import Process
from .process_design import ProcessDesign
from .process_design_to_machine_design_mapping import (
    ProcessDesignToMachineDesignMapping,
)
from .process_execution_error import ProcessExecutionError
from .process_to_machine_mapping_set import ProcessToMachineMappingSet
from .provided_service_instance_to_sw_cluster_design_p_port_prototype_mapping import (
    ProvidedServiceInstanceToSwClusterDesignPPortPrototypeMapping,
)
from .provided_someip_service_instance import ProvidedSomeipServiceInstance
from .provided_user_defined_service_instance import (
    ProvidedUserDefinedServiceInstance,
)
from .rapid_prototyping_scenario import RapidPrototypingScenario
from .raw_data_stream_client_interface import RawDataStreamClientInterface
from .raw_data_stream_deployment import RawDataStreamDeployment
from .raw_data_stream_grant_design import RawDataStreamGrantDesign
from .raw_data_stream_server_interface import RawDataStreamServerInterface
from .recovery_notification import RecoveryNotification
from .recovery_notification_to_p_port_prototype_mapping import (
    RecoveryNotificationToPPortPrototypeMapping,
)
from .reference_base import ReferenceBase
from .required_service_instance_to_sw_cluster_design_r_port_prototype_mapping import (
    RequiredServiceInstanceToSwClusterDesignRPortPrototypeMapping,
)
from .required_someip_service_instance import RequiredSomeipServiceInstance
from .required_user_defined_service_instance import (
    RequiredUserDefinedServiceInstance,
)
from .sdg_def import SdgDef
from .sec_oc_secure_com_props import SecOcSecureComProps
from .secure_communication_props_set import SecureCommunicationPropsSet
from .secured_i_pdu import SecuredIPdu
from .security_event_context_data_definition import (
    SecurityEventContextDataDefinition,
)
from .security_event_context_mapping_application import (
    SecurityEventContextMappingApplication,
)
from .security_event_context_mapping_bsw_module import (
    SecurityEventContextMappingBswModule,
)
from .security_event_context_mapping_comm_connector import (
    SecurityEventContextMappingCommConnector,
)
from .security_event_context_mapping_functional_cluster import (
    SecurityEventContextMappingFunctionalCluster,
)
from .security_event_definition import SecurityEventDefinition
from .security_event_filter_chain import SecurityEventFilterChain
from .security_event_mapping import SecurityEventMapping
from .security_event_report_instance_definition import (
    SecurityEventReportInstanceDefinition,
)
from .security_event_report_instance_value import (
    SecurityEventReportInstanceValue,
)
from .security_event_report_interface import SecurityEventReportInterface
from .security_event_report_to_security_event_definition_mapping import (
    SecurityEventReportToSecurityEventDefinitionMapping,
)
from .sender_receiver_interface import SenderReceiverInterface
from .sensor_actuator_sw_component_type import SensorActuatorSwComponentType
from .serialization_technology import SerializationTechnology
from .service_instance_collection_set import ServiceInstanceCollectionSet
from .service_instance_to_port_prototype_mapping import (
    ServiceInstanceToPortPrototypeMapping,
)
from .service_instance_to_signal_mapping import ServiceInstanceToSignalMapping
from .service_interface import ServiceInterface
from .service_interface_event_mapping import ServiceInterfaceEventMapping
from .service_interface_field_mapping import ServiceInterfaceFieldMapping
from .service_interface_method_mapping import ServiceInterfaceMethodMapping
from .service_interface_pedigree import ServiceInterfacePedigree
from .service_interface_trigger_mapping import ServiceInterfaceTriggerMapping
from .service_proxy_sw_component_type import ServiceProxySwComponentType
from .service_sw_component_type import ServiceSwComponentType
from .short_name_fragment import ShortNameFragment
from .signal_service_translation_props_set import (
    SignalServiceTranslationPropsSet,
)
from .sm_interacts_with_nm_mapping import SmInteractsWithNmMapping
from .so_ad_routing_group import SoAdRoutingGroup
from .socket_connection_ipdu_identifier_set import (
    SocketConnectionIpduIdentifierSet,
)
from .software_cluster import SoftwareCluster
from .software_cluster_design import SoftwareClusterDesign
from .software_cluster_diagnostic_deployment_props import (
    SoftwareClusterDiagnosticDeploymentProps,
)
from .software_package import SoftwarePackage
from .someip_data_prototype_transformation_props import (
    SomeipDataPrototypeTransformationProps,
)
from .someip_remote_multicast_config import SomeipRemoteMulticastConfig
from .someip_remote_unicast_config import SomeipRemoteUnicastConfig
from .someip_sd_client_event_group_timing_config import (
    SomeipSdClientEventGroupTimingConfig,
)
from .someip_sd_client_service_instance_config import (
    SomeipSdClientServiceInstanceConfig,
)
from .someip_sd_server_event_group_timing_config import (
    SomeipSdServerEventGroupTimingConfig,
)
from .someip_sd_server_service_instance_config import (
    SomeipSdServerServiceInstanceConfig,
)
from .someip_service_instance_to_machine_mapping import (
    SomeipServiceInstanceToMachineMapping,
)
from .someip_service_interface_deployment import (
    SomeipServiceInterfaceDeployment,
)
from .someip_tp_config import SomeipTpConfig
from .sovd_app_design import SovdAppDesign
from .sovd_component_design import SovdComponentDesign
from .sovd_sub_component_design import SovdSubComponentDesign
from .sovd_system_design import SovdSystemDesign
from .startup_config import StartupConfig
from .state_client_interface import StateClientInterface
from .state_dependent_firewall import StateDependentFirewall
from .state_management_diag_trigger_interface import (
    StateManagementDiagTriggerInterface,
)
from .state_management_em_error_interface import (
    StateManagementEmErrorInterface,
)
from .state_management_function_group_switch_notification_interface import (
    StateManagementFunctionGroupSwitchNotificationInterface,
)
from .state_management_phm_error_interface import (
    StateManagementPhmErrorInterface,
)
from .std_cpp_implementation_data_type import StdCppImplementationDataType
from .string import String
from .suspend_to_ram_hub_interface import SuspendToRamHubInterface
from .suspend_to_ram_hub_mapping import SuspendToRamHubMapping
from .suspend_to_ram_satellite_interface import SuspendToRamSatelliteInterface
from .suspend_to_ram_satellite_mapping import SuspendToRamSatelliteMapping
from .sw_addr_method import SwAddrMethod
from .sw_axis_type import SwAxisType
from .sw_base_type import SwBaseType
from .sw_component_mapping_constraints import SwComponentMappingConstraints
from .sw_record_layout import SwRecordLayout
from .sw_systemconst import SwSystemconst
from .sw_systemconstant_value_set import SwSystemconstantValueSet
from .swc_bsw_mapping import SwcBswMapping
from .swc_implementation import SwcImplementation
from .swc_timing import SwcTiming
from .synchronized_time_base_consumer_interface import (
    SynchronizedTimeBaseConsumerInterface,
)
from .synchronized_time_base_provider_interface import (
    SynchronizedTimeBaseProviderInterface,
)
from .system import System
from .system_com_spec_definition_set import SystemComSpecDefinitionSet
from .system_signal import SystemSignal
from .system_signal_group import SystemSignalGroup
from .system_timing import SystemTiming
from .tcp_option_filter_set import TcpOptionFilterSet
from .td_cp_software_cluster_mapping_set import TdCpSoftwareClusterMappingSet
from .time_base_provider_to_persistency_mapping import (
    TimeBaseProviderToPersistencyMapping,
)
from .time_sync_port_prototype_to_time_base_mapping import (
    TimeSyncPortPrototypeToTimeBaseMapping,
)
from .tls_connection_group import TlsConnectionGroup
from .tls_iam_remote_subject import TlsIamRemoteSubject
from .tls_secure_com_props import TlsSecureComProps
from .tlv_data_id_definition_set import TlvDataIdDefinitionSet
from .trace_switch_config import TraceSwitchConfig
from .transformation_props_set import TransformationPropsSet
from .transformation_props_to_service_interface_element_mapping import (
    TransformationPropsToServiceInterfaceElementMapping,
)
from .trigger_interface import TriggerInterface
from .ttcan_cluster import TtcanCluster
from .ucm_to_time_base_resource_mapping import UcmToTimeBaseResourceMapping
from .unit import Unit
from .unit_group import UnitGroup
from .user_defined_cluster import UserDefinedCluster
from .user_defined_ethernet_frame import UserDefinedEthernetFrame
from .user_defined_i_pdu import UserDefinedIPdu
from .user_defined_pdu import UserDefinedPdu
from .user_defined_service_instance_to_machine_mapping import (
    UserDefinedServiceInstanceToMachineMapping,
)
from .user_defined_service_interface_deployment import (
    UserDefinedServiceInterfaceDeployment,
)
from .vehicle_package import VehiclePackage
from .vfb_timing import VfbTiming
from .view_map_set import ViewMapSet
from .xcp_pdu import XcpPdu

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class ArPackage:
    """
    AUTOSAR package, allowing to create top level packages to structure the
    contained ARElements.

    ARPackages are open sets. This means that in a file based description
    system multiple files can be used to partially describe the contents of
    a package.

    This is an extended version of MSR's SW-SYSTEM.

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
    :ivar blueprint_policys: This role indicates whether the
        blueprintable element will be modifiable or not modifiable.
    :ivar short_name_pattern: This attribute represents the pattern
        which shall be used to build the shortName of the derived
        elements. As of now it is modeled as a String. In general it
        should follow the pattern:

        pattern = (placeholder | namePart)* placeholder = "{" namePart
        "}" namePart = identifier | "_"

        This is subject to be refined in subsequent versions.

        Note that this is marked as obsolete. Use the xml attribute
        namePattern instead as it applies to Identifier and CIdentifier
        (shortName, symbol etc.)
    :ivar reference_bases: This denotes the reference bases for the
        package. This is the basis for all relative references within
        the package. The base needs to be selected according to the base
        attribute within the references.
    :ivar elements: Elements that are part of this package
    :ivar ar_packages: This represents a sub package within an
        ARPackage, thus allowing for an unlimited package hierarchy.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for: ARPackage.arPackage
        Applicable for: AUTOSAR.arPackage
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
        name = "AR-PACKAGE"

    short_name: Identifier = field(
        metadata={
            "name": "SHORT-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        }
    )
    short_name_fragments: ArPackage.ShortNameFragments | None = field(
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
    annotations: ArPackage.Annotations | None = field(
        default=None,
        metadata={
            "name": "ANNOTATIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    blueprint_policys: ArPackage.BlueprintPolicys | None = field(
        default=None,
        metadata={
            "name": "BLUEPRINT-POLICYS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    short_name_pattern: String | None = field(
        default=None,
        metadata={
            "name": "SHORT-NAME-PATTERN",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    reference_bases: ArPackage.ReferenceBases | None = field(
        default=None,
        metadata={
            "name": "REFERENCE-BASES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    elements: ArPackage.Elements | None = field(
        default=None,
        metadata={
            "name": "ELEMENTS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    ar_packages: ArPackage.ArPackages | None = field(
        default=None,
        metadata={
            "name": "AR-PACKAGES",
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
    class BlueprintPolicys:
        blueprint_policy_list_or_blueprint_policy_not_modifiable_or_blueprint_policy_single: list[
            BlueprintPolicyList
            | BlueprintPolicyNotModifiable
            | BlueprintPolicySingle
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "BLUEPRINT-POLICY-LIST",
                        "type": BlueprintPolicyList,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BLUEPRINT-POLICY-NOT-MODIFIABLE",
                        "type": BlueprintPolicyNotModifiable,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BLUEPRINT-POLICY-SINGLE",
                        "type": BlueprintPolicySingle,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class ReferenceBases:
        reference_base: list[ReferenceBase] = field(
            default_factory=list,
            metadata={
                "name": "REFERENCE-BASE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class Elements:
        choice: list[
            AclObjectSet
            | AclOperation
            | AclPermission
            | AclRole
            | AdaptiveApplicationSwComponentType
            | AdaptiveFirewallToPortPrototypeMapping
            | AliasNameSet
            | Allocator
            | ApApplicationError
            | ApApplicationErrorDomain
            | ApApplicationErrorSet
            | ApmcDefinitionCollection
            | ApmcFunctionalClusterDef
            | ApmcFunctionalClusterValue
            | ApmcValueCollection
            | ApplicabilityInfoSet
            | ApplicationArrayDataType
            | ApplicationAssocMapDataType
            | ApplicationDeferredDataType
            | ApplicationInterface
            | ApplicationPartition
            | ApplicationPrimitiveDataType
            | ApplicationRecordDataType
            | ApplicationSwComponentType
            | ArtifactChecksumToCryptoProviderMapping
            | BlueprintMappingSet
            | BswCompositionTiming
            | BswEntryRelationshipSet
            | BswImplementation
            | BswModuleDescription
            | BswModuleEntry
            | BswModuleTiming
            | BuildActionManifest
            | BusMirrorChannelMappingCan
            | BusMirrorChannelMappingFlexray
            | BusMirrorChannelMappingIp
            | BusMirrorChannelMappingUserDefined
            | CalibrationParameterValueSet
            | CanCluster
            | CanFrame
            | CanSecConnectivityAssociation
            | CanTpConfig
            | CanXlProps
            | ClientIdDefinitionSet
            | ClientServerInterface
            | ClientServerInterfaceToBswModuleEntryBlueprintMapping
            | Collection
            | ComCertificateToCryptoCertificateMapping
            | ComEventGrant
            | ComEventGrantDesign
            | ComFieldGrant
            | ComFieldGrantDesign
            | ComFindServiceGrant
            | ComFindServiceGrantDesign
            | ComKeyToCryptoKeySlotMapping
            | ComMethodGrant
            | ComMethodGrantDesign
            | ComOfferServiceGrant
            | ComOfferServiceGrantDesign
            | ComSecOcToCryptoKeySlotMapping
            | ComTriggerGrant
            | ComTriggerGrantDesign
            | ComplexDeviceDriverSwComponentType
            | CompositionPPortToExecutablePPortMapping
            | CompositionRPortToExecutableRPortMapping
            | CompositionSwComponentType
            | CompuMethod
            | ConsistencyNeedsBlueprintSet
            | ConstantSpecification
            | ConstantSpecificationMappingSet
            | ConsumedProvidedServiceInstanceGroup
            | ContainerIPdu
            | CouplingElement
            | CpSoftwareCluster
            | CpSoftwareClusterBinaryManifestDescriptor
            | CpSoftwareClusterMappingSet
            | CpSoftwareClusterResourcePool
            | CpSwClusterResourceToDiagDataElemMapping
            | CpSwClusterResourceToDiagFunctionIdMapping
            | CpSwClusterToDiagEventMapping
            | CpSwClusterToDiagRoutineSubfunctionMapping
            | CryptoCertificateGroupInterface
            | CryptoCertificateGroupToPortPrototypeMapping
            | CryptoCertificateInterface
            | CryptoCertificateToPortPrototypeMapping
            | CryptoEllipticCurveProps
            | CryptoKeySlotClientInterface
            | CryptoKeySlotInterface
            | CryptoKeySlotToClientPortPrototypeMapping
            | CryptoKeySlotToPortPrototypeMapping
            | CryptoKeySlotUsageDesignMapping
            | CryptoKeySlotUserDesign
            | CryptoKeySlotUserDesignMapping
            | CryptoProviderInterface
            | CryptoProviderToPortPrototypeMapping
            | CryptoServiceCertificate
            | CryptoServiceKey
            | CryptoServicePrimitive
            | CryptoServiceQueue
            | CryptoSignatureScheme
            | CryptoTrustMasterInterface
            | CustomCppImplementationDataType
            | DataConstr
            | DataExchangePoint
            | DataTransformationSet
            | DataTypeMappingSet
            | DcmIPdu
            | DdsCpConfig
            | DdsProvidedServiceInstance
            | DdsRequiredServiceInstance
            | DdsSecureComProps
            | DdsSecureGovernance
            | DdsServiceInstanceToMachineMapping
            | DdsServiceInterfaceDeployment
            | DdsTopicAccessRule
            | DiagnosticAccessPermission
            | DiagnosticAging
            | DiagnosticAuthRole
            | DiagnosticAuthTransmitCertificate
            | DiagnosticAuthTransmitCertificateMapping
            | DiagnosticAuthenticationClass
            | DiagnosticAuthenticationConfiguration
            | DiagnosticAuthenticationInterface
            | DiagnosticAuthenticationPortMapping
            | DiagnosticClearCondition
            | DiagnosticClearConditionGroup
            | DiagnosticClearConditionPortMapping
            | DiagnosticClearDiagnosticInformation
            | DiagnosticClearDiagnosticInformationClass
            | DiagnosticClearResetEmissionRelatedInfo
            | DiagnosticClearResetEmissionRelatedInfoClass
            | DiagnosticComControl
            | DiagnosticComControlClass
            | DiagnosticComControlInterface
            | DiagnosticConditionInterface
            | DiagnosticConnection
            | DiagnosticContributionSet
            | DiagnosticControlDtcSetting
            | DiagnosticControlDtcSettingClass
            | DiagnosticCustomServiceClass
            | DiagnosticCustomServiceInstance
            | DiagnosticDataElementInterface
            | DiagnosticDataIdentifier
            | DiagnosticDataIdentifierGenericInterface
            | DiagnosticDataIdentifierInterface
            | DiagnosticDataIdentifierSet
            | DiagnosticDataPortMapping
            | DiagnosticDataTransfer
            | DiagnosticDataTransferClass
            | DiagnosticDeAuthentication
            | DiagnosticDemProvidedDataMapping
            | DiagnosticDoIpActivationLineInterface
            | DiagnosticDoIpActivationLinePortMapping
            | DiagnosticDoIpCustomPayloadRxInterface
            | DiagnosticDoIpCustomPayloadRxPortMapping
            | DiagnosticDoIpCustomPayloadTxInterface
            | DiagnosticDoIpCustomPayloadTxPortMapping
            | DiagnosticDoIpEntityIdentificationInterface
            | DiagnosticDoIpEntityIdentificationPortMapping
            | DiagnosticDoIpGroupIdentificationInterface
            | DiagnosticDoIpGroupIdentificationPortMapping
            | DiagnosticDoIpPowerModeInterface
            | DiagnosticDoIpPowerModePortMapping
            | DiagnosticDoIpTriggerVehicleAnnouncementInterface
            | DiagnosticDoIpTriggerVehicleAnnouncementPortMapping
            | DiagnosticDownloadInterface
            | DiagnosticDtcInformationInterface
            | DiagnosticDynamicDataIdentifier
            | DiagnosticDynamicallyDefineDataIdentifier
            | DiagnosticDynamicallyDefineDataIdentifierClass
            | DiagnosticEcuInstanceProps
            | DiagnosticEcuReset
            | DiagnosticEcuResetClass
            | DiagnosticEcuResetInterface
            | DiagnosticEdrDataProviderMapping
            | DiagnosticEdrSenderPortMapping
            | DiagnosticEdrServerPortMapping
            | DiagnosticEnableCondition
            | DiagnosticEnableConditionGroup
            | DiagnosticEnableConditionPortMapping
            | DiagnosticEnvironmentalCondition
            | DiagnosticEvent
            | DiagnosticEventInterface
            | DiagnosticEventPortMapping
            | DiagnosticEventToDebounceAlgorithmMapping
            | DiagnosticEventToEnableConditionGroupMapping
            | DiagnosticEventToOperationCycleMapping
            | DiagnosticEventToSecurityEventMapping
            | DiagnosticEventToStorageConditionGroupMapping
            | DiagnosticEventToTroubleCodeJ1939Mapping
            | DiagnosticEventToTroubleCodeUdsMapping
            | DiagnosticExtendedDataRecord
            | DiagnosticExtendedDataRecordClientPortMapping
            | DiagnosticExtendedDataRecordInterface
            | DiagnosticExternalAuthenticationInterface
            | DiagnosticExternalAuthenticationPortMapping
            | DiagnosticFimAliasEvent
            | DiagnosticFimAliasEventGroup
            | DiagnosticFimAliasEventGroupMapping
            | DiagnosticFimAliasEventMapping
            | DiagnosticFimEventGroup
            | DiagnosticFimFunctionMapping
            | DiagnosticFreezeFrame
            | DiagnosticFunctionIdentifier
            | DiagnosticFunctionIdentifierInhibit
            | DiagnosticGenericUdsInterface
            | DiagnosticIndicator
            | DiagnosticIndicatorInterface
            | DiagnosticIndicatorPortMapping
            | DiagnosticInfoType
            | DiagnosticInhibitSourceEventMapping
            | DiagnosticInputOutputControlGenericInterface
            | DiagnosticInputOutputControlInterface
            | DiagnosticInputOutputControlPortMapping
            | DiagnosticIoControl
            | DiagnosticIoControlClass
            | DiagnosticIumpr
            | DiagnosticIumprDenominatorGroup
            | DiagnosticIumprGroup
            | DiagnosticIumprToFunctionIdentifierMapping
            | DiagnosticJ1939ExpandedFreezeFrame
            | DiagnosticJ1939FreezeFrame
            | DiagnosticJ1939Node
            | DiagnosticJ1939Spn
            | DiagnosticJ1939SpnMapping
            | DiagnosticJ1939SwMapping
            | DiagnosticMasterToSlaveEventMapping
            | DiagnosticMasterToSlaveEventMappingSet
            | DiagnosticMeasurementIdentifier
            | DiagnosticMemoryDestinationMirror
            | DiagnosticMemoryDestinationPortMapping
            | DiagnosticMemoryDestinationPrimary
            | DiagnosticMemoryDestinationUserDefined
            | DiagnosticMemoryIdentifier
            | DiagnosticMonitorInterface
            | DiagnosticMonitorPortMapping
            | DiagnosticMultipleConditionInterface
            | DiagnosticMultipleConditionPortMapping
            | DiagnosticMultipleEventInterface
            | DiagnosticMultipleEventPortMapping
            | DiagnosticMultipleMonitorInterface
            | DiagnosticMultipleMonitorPortMapping
            | DiagnosticOperationCycle
            | DiagnosticOperationCycleInterface
            | DiagnosticOperationCyclePortMapping
            | DiagnosticParameterIdentifier
            | DiagnosticPowertrainFreezeFrame
            | DiagnosticProofOfOwnership
            | DiagnosticProtocol
            | DiagnosticProvidedDataMapping
            | DiagnosticReadDataByIdentifier
            | DiagnosticReadDataByIdentifierClass
            | DiagnosticReadDataByPeriodicId
            | DiagnosticReadDataByPeriodicIdClass
            | DiagnosticReadDtcInformation
            | DiagnosticReadDtcInformationClass
            | DiagnosticReadMemoryByAddress
            | DiagnosticReadMemoryByAddressClass
            | DiagnosticReadScalingDataByIdentifier
            | DiagnosticReadScalingDataByIdentifierClass
            | DiagnosticRequestControlOfOnBoardDevice
            | DiagnosticRequestControlOfOnBoardDeviceClass
            | DiagnosticRequestCurrentPowertrainData
            | DiagnosticRequestCurrentPowertrainDataClass
            | DiagnosticRequestDownload
            | DiagnosticRequestDownloadClass
            | DiagnosticRequestEmissionRelatedDtc
            | DiagnosticRequestEmissionRelatedDtcClass
            | DiagnosticRequestEmissionRelatedDtcPermanentStatus
            | DiagnosticRequestEmissionRelatedDtcPermanentStatusClass
            | DiagnosticRequestFileTransfer
            | DiagnosticRequestFileTransferClass
            | DiagnosticRequestFileTransferInterface
            | DiagnosticRequestOnBoardMonitoringTestResults
            | DiagnosticRequestOnBoardMonitoringTestResultsClass
            | DiagnosticRequestPowertrainFreezeFrameData
            | DiagnosticRequestPowertrainFreezeFrameDataClass
            | DiagnosticRequestUpload
            | DiagnosticRequestUploadClass
            | DiagnosticRequestVehicleInfo
            | DiagnosticRequestVehicleInfoClass
            | DiagnosticResponseOnEvent
            | DiagnosticResponseOnEventClass
            | DiagnosticRoutine
            | DiagnosticRoutineControl
            | DiagnosticRoutineControlClass
            | DiagnosticRoutineGenericInterface
            | DiagnosticRoutineInterface
            | DiagnosticSecureCodingMapping
            | DiagnosticSecurityAccess
            | DiagnosticSecurityAccessClass
            | DiagnosticSecurityEventReportingModeMapping
            | DiagnosticSecurityLevel
            | DiagnosticSecurityLevelInterface
            | DiagnosticSecurityLevelPortMapping
            | DiagnosticServiceDataMapping
            | DiagnosticServiceGenericMapping
            | DiagnosticServiceSwMapping
            | DiagnosticServiceTable
            | DiagnosticServiceValidationInterface
            | DiagnosticServiceValidationMapping
            | DiagnosticSession
            | DiagnosticSessionControl
            | DiagnosticSessionControlClass
            | DiagnosticSovdAuthorizationInterface
            | DiagnosticSovdAuthorizationPortMapping
            | DiagnosticSovdBulkData
            | DiagnosticSovdBulkDataInterface
            | DiagnosticSovdBulkDataPortMapping
            | DiagnosticSovdConfigContentMapping
            | DiagnosticSovdConfigurationBulkData
            | DiagnosticSovdConfigurationDataIdentifierMapping
            | DiagnosticSovdConfigurationInterface
            | DiagnosticSovdConfigurationParameter
            | DiagnosticSovdConfigurationPortMapping
            | DiagnosticSovdContent
            | DiagnosticSovdContentElementInterface
            | DiagnosticSovdContentGroup
            | DiagnosticSovdContentInterface
            | DiagnosticSovdContentPortMapping
            | DiagnosticSovdData
            | DiagnosticSovdDataCategory
            | DiagnosticSovdFaultMemoryAccess
            | DiagnosticSovdGroup
            | DiagnosticSovdLock
            | DiagnosticSovdLog
            | DiagnosticSovdMethod
            | DiagnosticSovdOperation
            | DiagnosticSovdOperationInterface
            | DiagnosticSovdOperationPortMapping
            | DiagnosticSovdProximityChallengeInterface
            | DiagnosticSovdProximityChallengePortMapping
            | DiagnosticSovdServiceValidationInterface
            | DiagnosticSovdServiceValidationPortMapping
            | DiagnosticSovdUpdate
            | DiagnosticSovdUpdateInterface
            | DiagnosticSovdUpdatePortMapping
            | DiagnosticStorageCondition
            | DiagnosticStorageConditionGroup
            | DiagnosticStorageConditionPortMapping
            | DiagnosticTestResult
            | DiagnosticTestRoutineIdentifier
            | DiagnosticTransferExit
            | DiagnosticTransferExitClass
            | DiagnosticTransmitCertificateInterface
            | DiagnosticTroubleCodeGroup
            | DiagnosticTroubleCodeJ1939
            | DiagnosticTroubleCodeObd
            | DiagnosticTroubleCodeProps
            | DiagnosticTroubleCodeUds
            | DiagnosticTroubleCodeUdsToClearConditionGroupMapping
            | DiagnosticTroubleCodeUdsToTroubleCodeObdMapping
            | DiagnosticUploadInterface
            | DiagnosticVerifyCertificateBidirectional
            | DiagnosticVerifyCertificateUnidirectional
            | DiagnosticWriteDataByIdentifier
            | DiagnosticWriteDataByIdentifierClass
            | DiagnosticWriteMemoryByAddress
            | DiagnosticWriteMemoryByAddressClass
            | DltApplicationToProcessMapping
            | DltArgumentPropsSet
            | DltContext
            | DltEcu
            | DltLogSink
            | DltLogSinkToPortPrototypeMapping
            | DltMessageCollectionSet
            | DoIpTpConfig
            | Documentation
            | E2EProfileCompatibilityProps
            | E2EProfileConfigurationSet
            | EcuAbstractionSwComponentType
            | EcuInstance
            | EcuTiming
            | EcucDefinitionCollection
            | EcucDestinationUriDefSet
            | EcucModuleConfigurationValues
            | EcucModuleDef
            | EcucValueCollection
            | EndToEndProtectionSet
            | EnumerationMappingTable
            | EthIpProps
            | EthTcpIpIcmpProps
            | EthTcpIpProps
            | EthTpConfig
            | EthernetCluster
            | EthernetFrame
            | EthernetRawDataStreamClientMapping
            | EthernetRawDataStreamGrant
            | EthernetRawDataStreamServerMapping
            | EthernetWakeupSleepOnDatalineConfigSet
            | EvaluatedVariantSet
            | Executable
            | FirewallRule
            | FirewallStateSwitchInterface
            | FlatMap
            | FlexrayArTpConfig
            | FlexrayCluster
            | FlexrayFrame
            | FlexrayTpConfig
            | FmFeature
            | FmFeatureMap
            | FmFeatureModel
            | FmFeatureSelectionSet
            | FunctionGroupPortMapping
            | FunctionGroupSet
            | FunctionalClusterInteractsWithDiagnosticEventMapping
            | FunctionalClusterInteractsWithPersistencyDeploymentMapping
            | FunctionalClusterToDltLogSinkMapping
            | FunctionalClusterToSecurityEventDefinitionMapping
            | Gateway
            | GeneralPurposeConnection
            | GeneralPurposeIPdu
            | GeneralPurposePdu
            | GenericEthernetFrame
            | GenericTpConnection
            | GlobalTimeDomain
            | HwCategory
            | HwElement
            | HwType
            | IPv6ExtHeaderFilterSet
            | ISignal
            | ISignalGroup
            | ISignalIPdu
            | ISignalIPduGroup
            | ISignalPortToDiagnosticEventMapping
            | IdsDesign
            | IdsmContextProviderInterface
            | IdsmContextProviderMapping
            | IdsmInstance
            | IdsmModuleInstantiationToCryptoKeySlotMapping
            | IdsmProperties
            | IdsmQualifiedEventReceiverInterface
            | IdsmQualifiedEventReceiverMapping
            | IdsmReportingModeProviderInterface
            | IdsmReportingModeProviderMapping
            | IdsmTimestampProviderInterface
            | IdsmTimestampProviderMapping
            | Ieee1722AcfBusPartRawDataStreamConsumerMapping
            | Ieee1722AcfBusRawDataStreamConsumerMapping
            | Ieee1722RawDataStreamConsumerInterface
            | Ieee1722RawDataStreamConsumerMapping
            | Ieee1722RawDataStreamProducerInterface
            | Ieee1722RawDataStreamProducerMapping
            | Ieee1722TpAafConnection
            | Ieee1722TpAcfConnection
            | Ieee1722TpConfig
            | Ieee1722TpCrfConnection
            | Ieee1722TpEthernetFrame
            | Ieee1722TpIidcConnection
            | Ieee1722TpRvfConnection
            | ImplementationDataType
            | ImpositionTimeDefinitionGroup
            | InterfaceMapping
            | InterpolationRoutineMappingSet
            | IpIamRemoteSubject
            | IpSecConfigProps
            | IpSecIamRemoteSubject
            | J1939Cluster
            | J1939ControllerApplication
            | J1939DcmIPdu
            | J1939ProtectedIPdu
            | J1939TpConfig
            | KeywordSet
            | LifeCycleInfoSet
            | LifeCycleStateDefinitionGroup
            | LinCluster
            | LinEventTriggeredFrame
            | LinSporadicFrame
            | LinTpConfig
            | LinUnconditionalFrame
            | LogAndTraceInterface
            | LogAndTraceMessageCollectionSet
            | LtMessageCollectionToPortPrototypeMapping
            | MacSecBypassedCommunication
            | MacSecConnectivityAssociation
            | MacSecGlobalKayProps
            | MacSecParticipantSet
            | Machine
            | MachineDesign
            | McFunction
            | McGroup
            | MessageToBypassCanSecCommunicationMapping
            | MessageToCanSecSecureChannelMapping
            | ModeDeclarationGroup
            | ModeDeclarationMappingSet
            | ModeSwitchInterface
            | MultiplexedIPdu
            | NPdu
            | NetworkHandlePortMapping
            | NetworkManagementPortInterface
            | NmConfig
            | NmHandleToFunctionGroupStateMapping
            | NmInteractsWithSmMapping
            | NmPdu
            | NvBlockSwComponentType
            | NvDataInterface
            | OsTaskProxy
            | ParameterInterface
            | ParameterSwComponentType
            | PdurIPduGroup
            | PersistencyDeploymentElementToCryptoKeySlotMapping
            | PersistencyDeploymentToCryptoKeySlotMapping
            | PersistencyDeploymentToDltLogSinkMapping
            | PersistencyFileStorage
            | PersistencyFileStorageInterface
            | PersistencyKeyValueStorage
            | PersistencyKeyValueStorageInterface
            | PersistencyPortPrototypeToFileStorageMapping
            | PersistencyPortPrototypeToKeyValueStorageMapping
            | PhmContributionToMachineMapping
            | PhmHealthChannelInterface
            | PhmHealthChannelRecoveryNotificationInterface
            | PhmRecoveryActionInterface
            | PhmSupervisedEntityInterface
            | PhmSupervisionRecoveryNotificationInterface
            | PhysicalDimension
            | PhysicalDimensionMappingSet
            | PlatformHealthManagementContribution
            | PlatformModuleEthernetEndpointConfiguration
            | PortInterfaceMappingSet
            | PortInterfaceToDataTypeMapping
            | PortPrototypeBlueprint
            | PosixGroup
            | PosixUser
            | PostBuildVariantCriterion
            | PostBuildVariantCriterionValueSet
            | PredefinedVariant
            | Process
            | ProcessDesign
            | ProcessDesignToMachineDesignMapping
            | ProcessExecutionError
            | ProcessToMachineMappingSet
            | ProvidedServiceInstanceToSwClusterDesignPPortPrototypeMapping
            | ProvidedSomeipServiceInstance
            | ProvidedUserDefinedServiceInstance
            | RapidPrototypingScenario
            | RawDataStreamClientInterface
            | RawDataStreamDeployment
            | RawDataStreamGrantDesign
            | RawDataStreamServerInterface
            | RecoveryNotification
            | RecoveryNotificationToPPortPrototypeMapping
            | RequiredServiceInstanceToSwClusterDesignRPortPrototypeMapping
            | RequiredSomeipServiceInstance
            | RequiredUserDefinedServiceInstance
            | SdgDef
            | SecOcSecureComProps
            | SecureCommunicationPropsSet
            | SecuredIPdu
            | SecurityEventContextDataDefinition
            | SecurityEventContextMappingApplication
            | SecurityEventContextMappingBswModule
            | SecurityEventContextMappingCommConnector
            | SecurityEventContextMappingFunctionalCluster
            | SecurityEventDefinition
            | SecurityEventFilterChain
            | SecurityEventMapping
            | SecurityEventReportInstanceDefinition
            | SecurityEventReportInstanceValue
            | SecurityEventReportInterface
            | SecurityEventReportToSecurityEventDefinitionMapping
            | SenderReceiverInterface
            | SensorActuatorSwComponentType
            | SerializationTechnology
            | ServiceInstanceCollectionSet
            | ServiceInstanceToPortPrototypeMapping
            | ServiceInstanceToSignalMapping
            | ServiceInterface
            | ServiceInterfaceEventMapping
            | ServiceInterfaceFieldMapping
            | ServiceInterfaceMethodMapping
            | ServiceInterfacePedigree
            | ServiceInterfaceTriggerMapping
            | ServiceProxySwComponentType
            | ServiceSwComponentType
            | SignalServiceTranslationPropsSet
            | SmInteractsWithNmMapping
            | SoAdRoutingGroup
            | SocketConnectionIpduIdentifierSet
            | SoftwareCluster
            | SoftwareClusterDesign
            | SoftwareClusterDiagnosticDeploymentProps
            | SoftwarePackage
            | SomeipDataPrototypeTransformationProps
            | SomeipRemoteMulticastConfig
            | SomeipRemoteUnicastConfig
            | SomeipSdClientEventGroupTimingConfig
            | SomeipSdClientServiceInstanceConfig
            | SomeipSdServerEventGroupTimingConfig
            | SomeipSdServerServiceInstanceConfig
            | SomeipServiceInstanceToMachineMapping
            | SomeipServiceInterfaceDeployment
            | SomeipTpConfig
            | SovdAppDesign
            | SovdComponentDesign
            | SovdSubComponentDesign
            | SovdSystemDesign
            | StartupConfig
            | StateClientInterface
            | StateDependentFirewall
            | StateManagementDiagTriggerInterface
            | StateManagementEmErrorInterface
            | StateManagementFunctionGroupSwitchNotificationInterface
            | StateManagementPhmErrorInterface
            | StdCppImplementationDataType
            | SuspendToRamHubInterface
            | SuspendToRamHubMapping
            | SuspendToRamSatelliteInterface
            | SuspendToRamSatelliteMapping
            | SwAddrMethod
            | SwAxisType
            | SwBaseType
            | SwComponentMappingConstraints
            | SwRecordLayout
            | SwSystemconst
            | SwSystemconstantValueSet
            | SwcBswMapping
            | SwcImplementation
            | SwcTiming
            | SynchronizedTimeBaseConsumerInterface
            | SynchronizedTimeBaseProviderInterface
            | System
            | SystemComSpecDefinitionSet
            | SystemSignal
            | SystemSignalGroup
            | SystemTiming
            | TcpOptionFilterSet
            | TdCpSoftwareClusterMappingSet
            | TimeBaseProviderToPersistencyMapping
            | TimeSyncPortPrototypeToTimeBaseMapping
            | TlsConnectionGroup
            | TlsIamRemoteSubject
            | TlsSecureComProps
            | TlvDataIdDefinitionSet
            | TraceSwitchConfig
            | TransformationPropsSet
            | TransformationPropsToServiceInterfaceElementMapping
            | TriggerInterface
            | TtcanCluster
            | UcmToTimeBaseResourceMapping
            | Unit
            | UnitGroup
            | UserDefinedCluster
            | UserDefinedEthernetFrame
            | UserDefinedIPdu
            | UserDefinedPdu
            | UserDefinedServiceInstanceToMachineMapping
            | UserDefinedServiceInterfaceDeployment
            | VehiclePackage
            | VfbTiming
            | ViewMapSet
            | XcpPdu
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "ACL-OBJECT-SET",
                        "type": AclObjectSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ACL-OPERATION",
                        "type": AclOperation,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ACL-PERMISSION",
                        "type": AclPermission,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ACL-ROLE",
                        "type": AclRole,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ADAPTIVE-APPLICATION-SW-COMPONENT-TYPE",
                        "type": AdaptiveApplicationSwComponentType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ADAPTIVE-FIREWALL-TO-PORT-PROTOTYPE-MAPPING",
                        "type": AdaptiveFirewallToPortPrototypeMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ALIAS-NAME-SET",
                        "type": AliasNameSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ALLOCATOR",
                        "type": Allocator,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "AP-APPLICATION-ERROR",
                        "type": ApApplicationError,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "AP-APPLICATION-ERROR-DOMAIN",
                        "type": ApApplicationErrorDomain,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "AP-APPLICATION-ERROR-SET",
                        "type": ApApplicationErrorSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "APMC-DEFINITION-COLLECTION",
                        "type": ApmcDefinitionCollection,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "APMC-FUNCTIONAL-CLUSTER-DEF",
                        "type": ApmcFunctionalClusterDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "APMC-FUNCTIONAL-CLUSTER-VALUE",
                        "type": ApmcFunctionalClusterValue,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "APMC-VALUE-COLLECTION",
                        "type": ApmcValueCollection,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "APPLICABILITY-INFO-SET",
                        "type": ApplicabilityInfoSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "APPLICATION-ARRAY-DATA-TYPE",
                        "type": ApplicationArrayDataType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "APPLICATION-ASSOC-MAP-DATA-TYPE",
                        "type": ApplicationAssocMapDataType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "APPLICATION-DEFERRED-DATA-TYPE",
                        "type": ApplicationDeferredDataType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "APPLICATION-INTERFACE",
                        "type": ApplicationInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "APPLICATION-PARTITION",
                        "type": ApplicationPartition,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "APPLICATION-PRIMITIVE-DATA-TYPE",
                        "type": ApplicationPrimitiveDataType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "APPLICATION-RECORD-DATA-TYPE",
                        "type": ApplicationRecordDataType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "APPLICATION-SW-COMPONENT-TYPE",
                        "type": ApplicationSwComponentType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ARTIFACT-CHECKSUM-TO-CRYPTO-PROVIDER-MAPPING",
                        "type": ArtifactChecksumToCryptoProviderMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BLUEPRINT-MAPPING-SET",
                        "type": BlueprintMappingSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BSW-COMPOSITION-TIMING",
                        "type": BswCompositionTiming,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BSW-ENTRY-RELATIONSHIP-SET",
                        "type": BswEntryRelationshipSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BSW-IMPLEMENTATION",
                        "type": BswImplementation,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BSW-MODULE-DESCRIPTION",
                        "type": BswModuleDescription,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BSW-MODULE-ENTRY",
                        "type": BswModuleEntry,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BSW-MODULE-TIMING",
                        "type": BswModuleTiming,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BUILD-ACTION-MANIFEST",
                        "type": BuildActionManifest,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BUS-MIRROR-CHANNEL-MAPPING-CAN",
                        "type": BusMirrorChannelMappingCan,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BUS-MIRROR-CHANNEL-MAPPING-FLEXRAY",
                        "type": BusMirrorChannelMappingFlexray,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BUS-MIRROR-CHANNEL-MAPPING-IP",
                        "type": BusMirrorChannelMappingIp,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "BUS-MIRROR-CHANNEL-MAPPING-USER-DEFINED",
                        "type": BusMirrorChannelMappingUserDefined,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CALIBRATION-PARAMETER-VALUE-SET",
                        "type": CalibrationParameterValueSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CAN-CLUSTER",
                        "type": CanCluster,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CAN-FRAME",
                        "type": CanFrame,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CAN-SEC-CONNECTIVITY-ASSOCIATION",
                        "type": CanSecConnectivityAssociation,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CAN-TP-CONFIG",
                        "type": CanTpConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CAN-XL-PROPS",
                        "type": CanXlProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CLIENT-ID-DEFINITION-SET",
                        "type": ClientIdDefinitionSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CLIENT-SERVER-INTERFACE",
                        "type": ClientServerInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CLIENT-SERVER-INTERFACE-TO-BSW-MODULE-ENTRY-BLUEPRINT-MAPPING",
                        "type": ClientServerInterfaceToBswModuleEntryBlueprintMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COLLECTION",
                        "type": Collection,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COM-CERTIFICATE-TO-CRYPTO-CERTIFICATE-MAPPING",
                        "type": ComCertificateToCryptoCertificateMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COM-EVENT-GRANT",
                        "type": ComEventGrant,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COM-EVENT-GRANT-DESIGN",
                        "type": ComEventGrantDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COM-FIELD-GRANT",
                        "type": ComFieldGrant,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COM-FIELD-GRANT-DESIGN",
                        "type": ComFieldGrantDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COM-FIND-SERVICE-GRANT",
                        "type": ComFindServiceGrant,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COM-FIND-SERVICE-GRANT-DESIGN",
                        "type": ComFindServiceGrantDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COM-KEY-TO-CRYPTO-KEY-SLOT-MAPPING",
                        "type": ComKeyToCryptoKeySlotMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COM-METHOD-GRANT",
                        "type": ComMethodGrant,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COM-METHOD-GRANT-DESIGN",
                        "type": ComMethodGrantDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COM-OFFER-SERVICE-GRANT",
                        "type": ComOfferServiceGrant,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COM-OFFER-SERVICE-GRANT-DESIGN",
                        "type": ComOfferServiceGrantDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COM-SEC-OC-TO-CRYPTO-KEY-SLOT-MAPPING",
                        "type": ComSecOcToCryptoKeySlotMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COM-TRIGGER-GRANT",
                        "type": ComTriggerGrant,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COM-TRIGGER-GRANT-DESIGN",
                        "type": ComTriggerGrantDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COMPLEX-DEVICE-DRIVER-SW-COMPONENT-TYPE",
                        "type": ComplexDeviceDriverSwComponentType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COMPOSITION-P-PORT-TO-EXECUTABLE-P-PORT-MAPPING",
                        "type": CompositionPPortToExecutablePPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COMPOSITION-R-PORT-TO-EXECUTABLE-R-PORT-MAPPING",
                        "type": CompositionRPortToExecutableRPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COMPOSITION-SW-COMPONENT-TYPE",
                        "type": CompositionSwComponentType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COMPU-METHOD",
                        "type": CompuMethod,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CONSISTENCY-NEEDS-BLUEPRINT-SET",
                        "type": ConsistencyNeedsBlueprintSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CONSTANT-SPECIFICATION",
                        "type": ConstantSpecification,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CONSTANT-SPECIFICATION-MAPPING-SET",
                        "type": ConstantSpecificationMappingSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CONSUMED-PROVIDED-SERVICE-INSTANCE-GROUP",
                        "type": ConsumedProvidedServiceInstanceGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CONTAINER-I-PDU",
                        "type": ContainerIPdu,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "COUPLING-ELEMENT",
                        "type": CouplingElement,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CP-SOFTWARE-CLUSTER",
                        "type": CpSoftwareCluster,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CP-SOFTWARE-CLUSTER-BINARY-MANIFEST-DESCRIPTOR",
                        "type": CpSoftwareClusterBinaryManifestDescriptor,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CP-SOFTWARE-CLUSTER-MAPPING-SET",
                        "type": CpSoftwareClusterMappingSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CP-SOFTWARE-CLUSTER-RESOURCE-POOL",
                        "type": CpSoftwareClusterResourcePool,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CP-SW-CLUSTER-RESOURCE-TO-DIAG-DATA-ELEM-MAPPING",
                        "type": CpSwClusterResourceToDiagDataElemMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CP-SW-CLUSTER-RESOURCE-TO-DIAG-FUNCTION-ID-MAPPING",
                        "type": CpSwClusterResourceToDiagFunctionIdMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CP-SW-CLUSTER-TO-DIAG-EVENT-MAPPING",
                        "type": CpSwClusterToDiagEventMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CP-SW-CLUSTER-TO-DIAG-ROUTINE-SUBFUNCTION-MAPPING",
                        "type": CpSwClusterToDiagRoutineSubfunctionMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-CERTIFICATE-GROUP-INTERFACE",
                        "type": CryptoCertificateGroupInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-CERTIFICATE-GROUP-TO-PORT-PROTOTYPE-MAPPING",
                        "type": CryptoCertificateGroupToPortPrototypeMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-CERTIFICATE-INTERFACE",
                        "type": CryptoCertificateInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-CERTIFICATE-TO-PORT-PROTOTYPE-MAPPING",
                        "type": CryptoCertificateToPortPrototypeMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-ELLIPTIC-CURVE-PROPS",
                        "type": CryptoEllipticCurveProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-KEY-SLOT-CLIENT-INTERFACE",
                        "type": CryptoKeySlotClientInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-KEY-SLOT-INTERFACE",
                        "type": CryptoKeySlotInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-KEY-SLOT-TO-CLIENT-PORT-PROTOTYPE-MAPPING",
                        "type": CryptoKeySlotToClientPortPrototypeMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-KEY-SLOT-TO-PORT-PROTOTYPE-MAPPING",
                        "type": CryptoKeySlotToPortPrototypeMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-KEY-SLOT-USAGE-DESIGN-MAPPING",
                        "type": CryptoKeySlotUsageDesignMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-KEY-SLOT-USER-DESIGN",
                        "type": CryptoKeySlotUserDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-KEY-SLOT-USER-DESIGN-MAPPING",
                        "type": CryptoKeySlotUserDesignMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-PROVIDER-INTERFACE",
                        "type": CryptoProviderInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-PROVIDER-TO-PORT-PROTOTYPE-MAPPING",
                        "type": CryptoProviderToPortPrototypeMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-SERVICE-CERTIFICATE",
                        "type": CryptoServiceCertificate,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-SERVICE-KEY",
                        "type": CryptoServiceKey,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-SERVICE-PRIMITIVE",
                        "type": CryptoServicePrimitive,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-SERVICE-QUEUE",
                        "type": CryptoServiceQueue,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-SIGNATURE-SCHEME",
                        "type": CryptoSignatureScheme,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CRYPTO-TRUST-MASTER-INTERFACE",
                        "type": CryptoTrustMasterInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CUSTOM-CPP-IMPLEMENTATION-DATA-TYPE",
                        "type": CustomCppImplementationDataType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DATA-CONSTR",
                        "type": DataConstr,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DATA-EXCHANGE-POINT",
                        "type": DataExchangePoint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DATA-TRANSFORMATION-SET",
                        "type": DataTransformationSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DATA-TYPE-MAPPING-SET",
                        "type": DataTypeMappingSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DCM-I-PDU",
                        "type": DcmIPdu,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DDS-CP-CONFIG",
                        "type": DdsCpConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DDS-PROVIDED-SERVICE-INSTANCE",
                        "type": DdsProvidedServiceInstance,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DDS-REQUIRED-SERVICE-INSTANCE",
                        "type": DdsRequiredServiceInstance,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DDS-SECURE-COM-PROPS",
                        "type": DdsSecureComProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DDS-SECURE-GOVERNANCE",
                        "type": DdsSecureGovernance,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DDS-SERVICE-INSTANCE-TO-MACHINE-MAPPING",
                        "type": DdsServiceInstanceToMachineMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DDS-SERVICE-INTERFACE-DEPLOYMENT",
                        "type": DdsServiceInterfaceDeployment,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DDS-TOPIC-ACCESS-RULE",
                        "type": DdsTopicAccessRule,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-ACCESS-PERMISSION",
                        "type": DiagnosticAccessPermission,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-AGING",
                        "type": DiagnosticAging,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-AUTH-ROLE",
                        "type": DiagnosticAuthRole,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-AUTH-TRANSMIT-CERTIFICATE",
                        "type": DiagnosticAuthTransmitCertificate,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-AUTH-TRANSMIT-CERTIFICATE-MAPPING",
                        "type": DiagnosticAuthTransmitCertificateMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-AUTHENTICATION-CLASS",
                        "type": DiagnosticAuthenticationClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-AUTHENTICATION-CONFIGURATION",
                        "type": DiagnosticAuthenticationConfiguration,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-AUTHENTICATION-INTERFACE",
                        "type": DiagnosticAuthenticationInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-AUTHENTICATION-PORT-MAPPING",
                        "type": DiagnosticAuthenticationPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-CLEAR-CONDITION",
                        "type": DiagnosticClearCondition,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-CLEAR-CONDITION-GROUP",
                        "type": DiagnosticClearConditionGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-CLEAR-CONDITION-PORT-MAPPING",
                        "type": DiagnosticClearConditionPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-CLEAR-DIAGNOSTIC-INFORMATION",
                        "type": DiagnosticClearDiagnosticInformation,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-CLEAR-DIAGNOSTIC-INFORMATION-CLASS",
                        "type": DiagnosticClearDiagnosticInformationClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-CLEAR-RESET-EMISSION-RELATED-INFO",
                        "type": DiagnosticClearResetEmissionRelatedInfo,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-CLEAR-RESET-EMISSION-RELATED-INFO-CLASS",
                        "type": DiagnosticClearResetEmissionRelatedInfoClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-COM-CONTROL",
                        "type": DiagnosticComControl,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-COM-CONTROL-CLASS",
                        "type": DiagnosticComControlClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-COM-CONTROL-INTERFACE",
                        "type": DiagnosticComControlInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-CONDITION-INTERFACE",
                        "type": DiagnosticConditionInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-CONNECTION",
                        "type": DiagnosticConnection,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-CONTRIBUTION-SET",
                        "type": DiagnosticContributionSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-CONTROL-DTC-SETTING",
                        "type": DiagnosticControlDtcSetting,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-CONTROL-DTC-SETTING-CLASS",
                        "type": DiagnosticControlDtcSettingClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-CUSTOM-SERVICE-CLASS",
                        "type": DiagnosticCustomServiceClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-CUSTOM-SERVICE-INSTANCE",
                        "type": DiagnosticCustomServiceInstance,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DATA-ELEMENT-INTERFACE",
                        "type": DiagnosticDataElementInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DATA-IDENTIFIER",
                        "type": DiagnosticDataIdentifier,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DATA-IDENTIFIER-GENERIC-INTERFACE",
                        "type": DiagnosticDataIdentifierGenericInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DATA-IDENTIFIER-INTERFACE",
                        "type": DiagnosticDataIdentifierInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DATA-IDENTIFIER-SET",
                        "type": DiagnosticDataIdentifierSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DATA-PORT-MAPPING",
                        "type": DiagnosticDataPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DATA-TRANSFER",
                        "type": DiagnosticDataTransfer,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DATA-TRANSFER-CLASS",
                        "type": DiagnosticDataTransferClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DE-AUTHENTICATION",
                        "type": DiagnosticDeAuthentication,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DEM-PROVIDED-DATA-MAPPING",
                        "type": DiagnosticDemProvidedDataMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DO-IP-ACTIVATION-LINE-INTERFACE",
                        "type": DiagnosticDoIpActivationLineInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DO-IP-ACTIVATION-LINE-PORT-MAPPING",
                        "type": DiagnosticDoIpActivationLinePortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DO-IP-CUSTOM-PAYLOAD-RX-INTERFACE",
                        "type": DiagnosticDoIpCustomPayloadRxInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DO-IP-CUSTOM-PAYLOAD-RX-PORT-MAPPING",
                        "type": DiagnosticDoIpCustomPayloadRxPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DO-IP-CUSTOM-PAYLOAD-TX-INTERFACE",
                        "type": DiagnosticDoIpCustomPayloadTxInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DO-IP-CUSTOM-PAYLOAD-TX-PORT-MAPPING",
                        "type": DiagnosticDoIpCustomPayloadTxPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DO-IP-ENTITY-IDENTIFICATION-INTERFACE",
                        "type": DiagnosticDoIpEntityIdentificationInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DO-IP-ENTITY-IDENTIFICATION-PORT-MAPPING",
                        "type": DiagnosticDoIpEntityIdentificationPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DO-IP-GROUP-IDENTIFICATION-INTERFACE",
                        "type": DiagnosticDoIpGroupIdentificationInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DO-IP-GROUP-IDENTIFICATION-PORT-MAPPING",
                        "type": DiagnosticDoIpGroupIdentificationPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DO-IP-POWER-MODE-INTERFACE",
                        "type": DiagnosticDoIpPowerModeInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DO-IP-POWER-MODE-PORT-MAPPING",
                        "type": DiagnosticDoIpPowerModePortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DO-IP-TRIGGER-VEHICLE-ANNOUNCEMENT-INTERFACE",
                        "type": DiagnosticDoIpTriggerVehicleAnnouncementInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DO-IP-TRIGGER-VEHICLE-ANNOUNCEMENT-PORT-MAPPING",
                        "type": DiagnosticDoIpTriggerVehicleAnnouncementPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DOWNLOAD-INTERFACE",
                        "type": DiagnosticDownloadInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DTC-INFORMATION-INTERFACE",
                        "type": DiagnosticDtcInformationInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DYNAMIC-DATA-IDENTIFIER",
                        "type": DiagnosticDynamicDataIdentifier,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DYNAMICALLY-DEFINE-DATA-IDENTIFIER",
                        "type": DiagnosticDynamicallyDefineDataIdentifier,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-DYNAMICALLY-DEFINE-DATA-IDENTIFIER-CLASS",
                        "type": DiagnosticDynamicallyDefineDataIdentifierClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-ECU-INSTANCE-PROPS",
                        "type": DiagnosticEcuInstanceProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-ECU-RESET",
                        "type": DiagnosticEcuReset,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-ECU-RESET-CLASS",
                        "type": DiagnosticEcuResetClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-ECU-RESET-INTERFACE",
                        "type": DiagnosticEcuResetInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EDR-DATA-PROVIDER-MAPPING",
                        "type": DiagnosticEdrDataProviderMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EDR-SENDER-PORT-MAPPING",
                        "type": DiagnosticEdrSenderPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EDR-SERVER-PORT-MAPPING",
                        "type": DiagnosticEdrServerPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-ENABLE-CONDITION",
                        "type": DiagnosticEnableCondition,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-ENABLE-CONDITION-GROUP",
                        "type": DiagnosticEnableConditionGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-ENABLE-CONDITION-PORT-MAPPING",
                        "type": DiagnosticEnableConditionPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-ENVIRONMENTAL-CONDITION",
                        "type": DiagnosticEnvironmentalCondition,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EVENT",
                        "type": DiagnosticEvent,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EVENT-INTERFACE",
                        "type": DiagnosticEventInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EVENT-PORT-MAPPING",
                        "type": DiagnosticEventPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EVENT-TO-DEBOUNCE-ALGORITHM-MAPPING",
                        "type": DiagnosticEventToDebounceAlgorithmMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EVENT-TO-ENABLE-CONDITION-GROUP-MAPPING",
                        "type": DiagnosticEventToEnableConditionGroupMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EVENT-TO-OPERATION-CYCLE-MAPPING",
                        "type": DiagnosticEventToOperationCycleMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EVENT-TO-SECURITY-EVENT-MAPPING",
                        "type": DiagnosticEventToSecurityEventMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EVENT-TO-STORAGE-CONDITION-GROUP-MAPPING",
                        "type": DiagnosticEventToStorageConditionGroupMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EVENT-TO-TROUBLE-CODE-J-1939-MAPPING",
                        "type": DiagnosticEventToTroubleCodeJ1939Mapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EVENT-TO-TROUBLE-CODE-UDS-MAPPING",
                        "type": DiagnosticEventToTroubleCodeUdsMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EXTENDED-DATA-RECORD",
                        "type": DiagnosticExtendedDataRecord,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EXTENDED-DATA-RECORD-CLIENT-PORT-MAPPING",
                        "type": DiagnosticExtendedDataRecordClientPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EXTENDED-DATA-RECORD-INTERFACE",
                        "type": DiagnosticExtendedDataRecordInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EXTERNAL-AUTHENTICATION-INTERFACE",
                        "type": DiagnosticExternalAuthenticationInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-EXTERNAL-AUTHENTICATION-PORT-MAPPING",
                        "type": DiagnosticExternalAuthenticationPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-FIM-ALIAS-EVENT",
                        "type": DiagnosticFimAliasEvent,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-FIM-ALIAS-EVENT-GROUP",
                        "type": DiagnosticFimAliasEventGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-FIM-ALIAS-EVENT-GROUP-MAPPING",
                        "type": DiagnosticFimAliasEventGroupMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-FIM-ALIAS-EVENT-MAPPING",
                        "type": DiagnosticFimAliasEventMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-FIM-EVENT-GROUP",
                        "type": DiagnosticFimEventGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-FIM-FUNCTION-MAPPING",
                        "type": DiagnosticFimFunctionMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-FREEZE-FRAME",
                        "type": DiagnosticFreezeFrame,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-FUNCTION-IDENTIFIER",
                        "type": DiagnosticFunctionIdentifier,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-FUNCTION-IDENTIFIER-INHIBIT",
                        "type": DiagnosticFunctionIdentifierInhibit,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-GENERIC-UDS-INTERFACE",
                        "type": DiagnosticGenericUdsInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-INDICATOR",
                        "type": DiagnosticIndicator,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-INDICATOR-INTERFACE",
                        "type": DiagnosticIndicatorInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-INDICATOR-PORT-MAPPING",
                        "type": DiagnosticIndicatorPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-INFO-TYPE",
                        "type": DiagnosticInfoType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-INHIBIT-SOURCE-EVENT-MAPPING",
                        "type": DiagnosticInhibitSourceEventMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-INPUT-OUTPUT-CONTROL-GENERIC-INTERFACE",
                        "type": DiagnosticInputOutputControlGenericInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-INPUT-OUTPUT-CONTROL-INTERFACE",
                        "type": DiagnosticInputOutputControlInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-INPUT-OUTPUT-CONTROL-PORT-MAPPING",
                        "type": DiagnosticInputOutputControlPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-IO-CONTROL",
                        "type": DiagnosticIoControl,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-IO-CONTROL-CLASS",
                        "type": DiagnosticIoControlClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-IUMPR",
                        "type": DiagnosticIumpr,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-IUMPR-DENOMINATOR-GROUP",
                        "type": DiagnosticIumprDenominatorGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-IUMPR-GROUP",
                        "type": DiagnosticIumprGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-IUMPR-TO-FUNCTION-IDENTIFIER-MAPPING",
                        "type": DiagnosticIumprToFunctionIdentifierMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-J-1939-EXPANDED-FREEZE-FRAME",
                        "type": DiagnosticJ1939ExpandedFreezeFrame,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-J-1939-FREEZE-FRAME",
                        "type": DiagnosticJ1939FreezeFrame,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-J-1939-NODE",
                        "type": DiagnosticJ1939Node,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-J-1939-SPN",
                        "type": DiagnosticJ1939Spn,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-J-1939-SPN-MAPPING",
                        "type": DiagnosticJ1939SpnMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-J-1939-SW-MAPPING",
                        "type": DiagnosticJ1939SwMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-MASTER-TO-SLAVE-EVENT-MAPPING",
                        "type": DiagnosticMasterToSlaveEventMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-MASTER-TO-SLAVE-EVENT-MAPPING-SET",
                        "type": DiagnosticMasterToSlaveEventMappingSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-MEASUREMENT-IDENTIFIER",
                        "type": DiagnosticMeasurementIdentifier,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-MEMORY-DESTINATION-MIRROR",
                        "type": DiagnosticMemoryDestinationMirror,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-MEMORY-DESTINATION-PORT-MAPPING",
                        "type": DiagnosticMemoryDestinationPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-MEMORY-DESTINATION-PRIMARY",
                        "type": DiagnosticMemoryDestinationPrimary,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-MEMORY-DESTINATION-USER-DEFINED",
                        "type": DiagnosticMemoryDestinationUserDefined,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-MEMORY-IDENTIFIER",
                        "type": DiagnosticMemoryIdentifier,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-MONITOR-INTERFACE",
                        "type": DiagnosticMonitorInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-MONITOR-PORT-MAPPING",
                        "type": DiagnosticMonitorPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-MULTIPLE-CONDITION-INTERFACE",
                        "type": DiagnosticMultipleConditionInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-MULTIPLE-CONDITION-PORT-MAPPING",
                        "type": DiagnosticMultipleConditionPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-MULTIPLE-EVENT-INTERFACE",
                        "type": DiagnosticMultipleEventInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-MULTIPLE-EVENT-PORT-MAPPING",
                        "type": DiagnosticMultipleEventPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-MULTIPLE-MONITOR-INTERFACE",
                        "type": DiagnosticMultipleMonitorInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-MULTIPLE-MONITOR-PORT-MAPPING",
                        "type": DiagnosticMultipleMonitorPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-OPERATION-CYCLE",
                        "type": DiagnosticOperationCycle,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-OPERATION-CYCLE-INTERFACE",
                        "type": DiagnosticOperationCycleInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-OPERATION-CYCLE-PORT-MAPPING",
                        "type": DiagnosticOperationCyclePortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-PARAMETER-IDENTIFIER",
                        "type": DiagnosticParameterIdentifier,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-POWERTRAIN-FREEZE-FRAME",
                        "type": DiagnosticPowertrainFreezeFrame,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-PROOF-OF-OWNERSHIP",
                        "type": DiagnosticProofOfOwnership,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-PROTOCOL",
                        "type": DiagnosticProtocol,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-PROVIDED-DATA-MAPPING",
                        "type": DiagnosticProvidedDataMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-READ-DATA-BY-IDENTIFIER",
                        "type": DiagnosticReadDataByIdentifier,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-READ-DATA-BY-IDENTIFIER-CLASS",
                        "type": DiagnosticReadDataByIdentifierClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-READ-DATA-BY-PERIODIC-ID",
                        "type": DiagnosticReadDataByPeriodicId,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-READ-DATA-BY-PERIODIC-ID-CLASS",
                        "type": DiagnosticReadDataByPeriodicIdClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-READ-DTC-INFORMATION",
                        "type": DiagnosticReadDtcInformation,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-READ-DTC-INFORMATION-CLASS",
                        "type": DiagnosticReadDtcInformationClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-READ-MEMORY-BY-ADDRESS",
                        "type": DiagnosticReadMemoryByAddress,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-READ-MEMORY-BY-ADDRESS-CLASS",
                        "type": DiagnosticReadMemoryByAddressClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-READ-SCALING-DATA-BY-IDENTIFIER",
                        "type": DiagnosticReadScalingDataByIdentifier,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-READ-SCALING-DATA-BY-IDENTIFIER-CLASS",
                        "type": DiagnosticReadScalingDataByIdentifierClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-CONTROL-OF-ON-BOARD-DEVICE",
                        "type": DiagnosticRequestControlOfOnBoardDevice,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-CONTROL-OF-ON-BOARD-DEVICE-CLASS",
                        "type": DiagnosticRequestControlOfOnBoardDeviceClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-CURRENT-POWERTRAIN-DATA",
                        "type": DiagnosticRequestCurrentPowertrainData,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-CURRENT-POWERTRAIN-DATA-CLASS",
                        "type": DiagnosticRequestCurrentPowertrainDataClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-DOWNLOAD",
                        "type": DiagnosticRequestDownload,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-DOWNLOAD-CLASS",
                        "type": DiagnosticRequestDownloadClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-EMISSION-RELATED-DTC",
                        "type": DiagnosticRequestEmissionRelatedDtc,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-EMISSION-RELATED-DTC-CLASS",
                        "type": DiagnosticRequestEmissionRelatedDtcClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-EMISSION-RELATED-DTC-PERMANENT-STATUS",
                        "type": DiagnosticRequestEmissionRelatedDtcPermanentStatus,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-EMISSION-RELATED-DTC-PERMANENT-STATUS-CLASS",
                        "type": DiagnosticRequestEmissionRelatedDtcPermanentStatusClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-FILE-TRANSFER",
                        "type": DiagnosticRequestFileTransfer,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-FILE-TRANSFER-CLASS",
                        "type": DiagnosticRequestFileTransferClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-FILE-TRANSFER-INTERFACE",
                        "type": DiagnosticRequestFileTransferInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-ON-BOARD-MONITORING-TEST-RESULTS",
                        "type": DiagnosticRequestOnBoardMonitoringTestResults,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-ON-BOARD-MONITORING-TEST-RESULTS-CLASS",
                        "type": DiagnosticRequestOnBoardMonitoringTestResultsClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-POWERTRAIN-FREEZE-FRAME-DATA",
                        "type": DiagnosticRequestPowertrainFreezeFrameData,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-POWERTRAIN-FREEZE-FRAME-DATA-CLASS",
                        "type": DiagnosticRequestPowertrainFreezeFrameDataClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-UPLOAD",
                        "type": DiagnosticRequestUpload,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-UPLOAD-CLASS",
                        "type": DiagnosticRequestUploadClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-VEHICLE-INFO",
                        "type": DiagnosticRequestVehicleInfo,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-REQUEST-VEHICLE-INFO-CLASS",
                        "type": DiagnosticRequestVehicleInfoClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-RESPONSE-ON-EVENT",
                        "type": DiagnosticResponseOnEvent,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-RESPONSE-ON-EVENT-CLASS",
                        "type": DiagnosticResponseOnEventClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-ROUTINE",
                        "type": DiagnosticRoutine,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-ROUTINE-CONTROL",
                        "type": DiagnosticRoutineControl,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-ROUTINE-CONTROL-CLASS",
                        "type": DiagnosticRoutineControlClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-ROUTINE-GENERIC-INTERFACE",
                        "type": DiagnosticRoutineGenericInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-ROUTINE-INTERFACE",
                        "type": DiagnosticRoutineInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SECURE-CODING-MAPPING",
                        "type": DiagnosticSecureCodingMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SECURITY-ACCESS",
                        "type": DiagnosticSecurityAccess,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SECURITY-ACCESS-CLASS",
                        "type": DiagnosticSecurityAccessClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SECURITY-EVENT-REPORTING-MODE-MAPPING",
                        "type": DiagnosticSecurityEventReportingModeMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SECURITY-LEVEL",
                        "type": DiagnosticSecurityLevel,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SECURITY-LEVEL-INTERFACE",
                        "type": DiagnosticSecurityLevelInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SECURITY-LEVEL-PORT-MAPPING",
                        "type": DiagnosticSecurityLevelPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SERVICE-DATA-MAPPING",
                        "type": DiagnosticServiceDataMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SERVICE-GENERIC-MAPPING",
                        "type": DiagnosticServiceGenericMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SERVICE-SW-MAPPING",
                        "type": DiagnosticServiceSwMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SERVICE-TABLE",
                        "type": DiagnosticServiceTable,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SERVICE-VALIDATION-INTERFACE",
                        "type": DiagnosticServiceValidationInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SERVICE-VALIDATION-MAPPING",
                        "type": DiagnosticServiceValidationMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SESSION",
                        "type": DiagnosticSession,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SESSION-CONTROL",
                        "type": DiagnosticSessionControl,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SESSION-CONTROL-CLASS",
                        "type": DiagnosticSessionControlClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-AUTHORIZATION-INTERFACE",
                        "type": DiagnosticSovdAuthorizationInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-AUTHORIZATION-PORT-MAPPING",
                        "type": DiagnosticSovdAuthorizationPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-BULK-DATA",
                        "type": DiagnosticSovdBulkData,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-BULK-DATA-INTERFACE",
                        "type": DiagnosticSovdBulkDataInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-BULK-DATA-PORT-MAPPING",
                        "type": DiagnosticSovdBulkDataPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-CONFIG-CONTENT-MAPPING",
                        "type": DiagnosticSovdConfigContentMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-CONFIGURATION-BULK-DATA",
                        "type": DiagnosticSovdConfigurationBulkData,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-CONFIGURATION-DATA-IDENTIFIER-MAPPING",
                        "type": DiagnosticSovdConfigurationDataIdentifierMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-CONFIGURATION-INTERFACE",
                        "type": DiagnosticSovdConfigurationInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-CONFIGURATION-PARAMETER",
                        "type": DiagnosticSovdConfigurationParameter,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-CONFIGURATION-PORT-MAPPING",
                        "type": DiagnosticSovdConfigurationPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-CONTENT",
                        "type": DiagnosticSovdContent,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-CONTENT-ELEMENT-INTERFACE",
                        "type": DiagnosticSovdContentElementInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-CONTENT-GROUP",
                        "type": DiagnosticSovdContentGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-CONTENT-INTERFACE",
                        "type": DiagnosticSovdContentInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-CONTENT-PORT-MAPPING",
                        "type": DiagnosticSovdContentPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-DATA",
                        "type": DiagnosticSovdData,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-DATA-CATEGORY",
                        "type": DiagnosticSovdDataCategory,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-FAULT-MEMORY-ACCESS",
                        "type": DiagnosticSovdFaultMemoryAccess,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-GROUP",
                        "type": DiagnosticSovdGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-LOCK",
                        "type": DiagnosticSovdLock,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-LOG",
                        "type": DiagnosticSovdLog,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-METHOD",
                        "type": DiagnosticSovdMethod,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-OPERATION",
                        "type": DiagnosticSovdOperation,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-OPERATION-INTERFACE",
                        "type": DiagnosticSovdOperationInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-OPERATION-PORT-MAPPING",
                        "type": DiagnosticSovdOperationPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-PROXIMITY-CHALLENGE-INTERFACE",
                        "type": DiagnosticSovdProximityChallengeInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-PROXIMITY-CHALLENGE-PORT-MAPPING",
                        "type": DiagnosticSovdProximityChallengePortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-SERVICE-VALIDATION-INTERFACE",
                        "type": DiagnosticSovdServiceValidationInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-SERVICE-VALIDATION-PORT-MAPPING",
                        "type": DiagnosticSovdServiceValidationPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-UPDATE",
                        "type": DiagnosticSovdUpdate,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-UPDATE-INTERFACE",
                        "type": DiagnosticSovdUpdateInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-SOVD-UPDATE-PORT-MAPPING",
                        "type": DiagnosticSovdUpdatePortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-STORAGE-CONDITION",
                        "type": DiagnosticStorageCondition,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-STORAGE-CONDITION-GROUP",
                        "type": DiagnosticStorageConditionGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-STORAGE-CONDITION-PORT-MAPPING",
                        "type": DiagnosticStorageConditionPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-TEST-RESULT",
                        "type": DiagnosticTestResult,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-TEST-ROUTINE-IDENTIFIER",
                        "type": DiagnosticTestRoutineIdentifier,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-TRANSFER-EXIT",
                        "type": DiagnosticTransferExit,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-TRANSFER-EXIT-CLASS",
                        "type": DiagnosticTransferExitClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-TRANSMIT-CERTIFICATE-INTERFACE",
                        "type": DiagnosticTransmitCertificateInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-TROUBLE-CODE-GROUP",
                        "type": DiagnosticTroubleCodeGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-TROUBLE-CODE-J-1939",
                        "type": DiagnosticTroubleCodeJ1939,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-TROUBLE-CODE-OBD",
                        "type": DiagnosticTroubleCodeObd,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-TROUBLE-CODE-PROPS",
                        "type": DiagnosticTroubleCodeProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-TROUBLE-CODE-UDS",
                        "type": DiagnosticTroubleCodeUds,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-TROUBLE-CODE-UDS-TO-CLEAR-CONDITION-GROUP-MAPPING",
                        "type": DiagnosticTroubleCodeUdsToClearConditionGroupMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-TROUBLE-CODE-UDS-TO-TROUBLE-CODE-OBD-MAPPING",
                        "type": DiagnosticTroubleCodeUdsToTroubleCodeObdMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-UPLOAD-INTERFACE",
                        "type": DiagnosticUploadInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-VERIFY-CERTIFICATE-BIDIRECTIONAL",
                        "type": DiagnosticVerifyCertificateBidirectional,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-VERIFY-CERTIFICATE-UNIDIRECTIONAL",
                        "type": DiagnosticVerifyCertificateUnidirectional,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-WRITE-DATA-BY-IDENTIFIER",
                        "type": DiagnosticWriteDataByIdentifier,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-WRITE-DATA-BY-IDENTIFIER-CLASS",
                        "type": DiagnosticWriteDataByIdentifierClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-WRITE-MEMORY-BY-ADDRESS",
                        "type": DiagnosticWriteMemoryByAddress,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DIAGNOSTIC-WRITE-MEMORY-BY-ADDRESS-CLASS",
                        "type": DiagnosticWriteMemoryByAddressClass,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DLT-APPLICATION-TO-PROCESS-MAPPING",
                        "type": DltApplicationToProcessMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DLT-ARGUMENT-PROPS-SET",
                        "type": DltArgumentPropsSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DLT-CONTEXT",
                        "type": DltContext,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DLT-ECU",
                        "type": DltEcu,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DLT-LOG-SINK",
                        "type": DltLogSink,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DLT-LOG-SINK-TO-PORT-PROTOTYPE-MAPPING",
                        "type": DltLogSinkToPortPrototypeMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DLT-MESSAGE-COLLECTION-SET",
                        "type": DltMessageCollectionSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DO-IP-TP-CONFIG",
                        "type": DoIpTpConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "DOCUMENTATION",
                        "type": Documentation,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "E-2-E-PROFILE-COMPATIBILITY-PROPS",
                        "type": E2EProfileCompatibilityProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "E-2-E-PROFILE-CONFIGURATION-SET",
                        "type": E2EProfileConfigurationSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECU-ABSTRACTION-SW-COMPONENT-TYPE",
                        "type": EcuAbstractionSwComponentType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECU-INSTANCE",
                        "type": EcuInstance,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECU-TIMING",
                        "type": EcuTiming,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-DEFINITION-COLLECTION",
                        "type": EcucDefinitionCollection,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-DESTINATION-URI-DEF-SET",
                        "type": EcucDestinationUriDefSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-MODULE-CONFIGURATION-VALUES",
                        "type": EcucModuleConfigurationValues,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-MODULE-DEF",
                        "type": EcucModuleDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ECUC-VALUE-COLLECTION",
                        "type": EcucValueCollection,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "END-TO-END-PROTECTION-SET",
                        "type": EndToEndProtectionSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ENUMERATION-MAPPING-TABLE",
                        "type": EnumerationMappingTable,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ETH-IP-PROPS",
                        "type": EthIpProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ETH-TCP-IP-ICMP-PROPS",
                        "type": EthTcpIpIcmpProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ETH-TCP-IP-PROPS",
                        "type": EthTcpIpProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ETH-TP-CONFIG",
                        "type": EthTpConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ETHERNET-CLUSTER",
                        "type": EthernetCluster,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ETHERNET-FRAME",
                        "type": EthernetFrame,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ETHERNET-RAW-DATA-STREAM-CLIENT-MAPPING",
                        "type": EthernetRawDataStreamClientMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ETHERNET-RAW-DATA-STREAM-GRANT",
                        "type": EthernetRawDataStreamGrant,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ETHERNET-RAW-DATA-STREAM-SERVER-MAPPING",
                        "type": EthernetRawDataStreamServerMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ETHERNET-WAKEUP-SLEEP-ON-DATALINE-CONFIG-SET",
                        "type": EthernetWakeupSleepOnDatalineConfigSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "EVALUATED-VARIANT-SET",
                        "type": EvaluatedVariantSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "EXECUTABLE",
                        "type": Executable,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FIREWALL-RULE",
                        "type": FirewallRule,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FIREWALL-STATE-SWITCH-INTERFACE",
                        "type": FirewallStateSwitchInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FLAT-MAP",
                        "type": FlatMap,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FLEXRAY-AR-TP-CONFIG",
                        "type": FlexrayArTpConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FLEXRAY-CLUSTER",
                        "type": FlexrayCluster,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FLEXRAY-FRAME",
                        "type": FlexrayFrame,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FLEXRAY-TP-CONFIG",
                        "type": FlexrayTpConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FM-FEATURE",
                        "type": FmFeature,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FM-FEATURE-MAP",
                        "type": FmFeatureMap,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FM-FEATURE-MODEL",
                        "type": FmFeatureModel,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FM-FEATURE-SELECTION-SET",
                        "type": FmFeatureSelectionSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FUNCTION-GROUP-PORT-MAPPING",
                        "type": FunctionGroupPortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FUNCTION-GROUP-SET",
                        "type": FunctionGroupSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FUNCTIONAL-CLUSTER-INTERACTS-WITH-DIAGNOSTIC-EVENT-MAPPING",
                        "type": FunctionalClusterInteractsWithDiagnosticEventMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FUNCTIONAL-CLUSTER-INTERACTS-WITH-PERSISTENCY-DEPLOYMENT-MAPPING",
                        "type": FunctionalClusterInteractsWithPersistencyDeploymentMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FUNCTIONAL-CLUSTER-TO-DLT-LOG-SINK-MAPPING",
                        "type": FunctionalClusterToDltLogSinkMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FUNCTIONAL-CLUSTER-TO-SECURITY-EVENT-DEFINITION-MAPPING",
                        "type": FunctionalClusterToSecurityEventDefinitionMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "GATEWAY",
                        "type": Gateway,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "GENERAL-PURPOSE-CONNECTION",
                        "type": GeneralPurposeConnection,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "GENERAL-PURPOSE-I-PDU",
                        "type": GeneralPurposeIPdu,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "GENERAL-PURPOSE-PDU",
                        "type": GeneralPurposePdu,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "GENERIC-ETHERNET-FRAME",
                        "type": GenericEthernetFrame,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "GENERIC-TP-CONNECTION",
                        "type": GenericTpConnection,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "GLOBAL-TIME-DOMAIN",
                        "type": GlobalTimeDomain,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "HW-CATEGORY",
                        "type": HwCategory,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "HW-ELEMENT",
                        "type": HwElement,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "HW-TYPE",
                        "type": HwType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "I-PV-6-EXT-HEADER-FILTER-SET",
                        "type": IPv6ExtHeaderFilterSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "I-SIGNAL",
                        "type": ISignal,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "I-SIGNAL-GROUP",
                        "type": ISignalGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "I-SIGNAL-I-PDU",
                        "type": ISignalIPdu,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "I-SIGNAL-I-PDU-GROUP",
                        "type": ISignalIPduGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "I-SIGNAL-PORT-TO-DIAGNOSTIC-EVENT-MAPPING",
                        "type": ISignalPortToDiagnosticEventMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IDS-DESIGN",
                        "type": IdsDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IDSM-CONTEXT-PROVIDER-INTERFACE",
                        "type": IdsmContextProviderInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IDSM-CONTEXT-PROVIDER-MAPPING",
                        "type": IdsmContextProviderMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IDSM-INSTANCE",
                        "type": IdsmInstance,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IDSM-MODULE-INSTANTIATION-TO-CRYPTO-KEY-SLOT-MAPPING",
                        "type": IdsmModuleInstantiationToCryptoKeySlotMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IDSM-PROPERTIES",
                        "type": IdsmProperties,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IDSM-QUALIFIED-EVENT-RECEIVER-INTERFACE",
                        "type": IdsmQualifiedEventReceiverInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IDSM-QUALIFIED-EVENT-RECEIVER-MAPPING",
                        "type": IdsmQualifiedEventReceiverMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IDSM-REPORTING-MODE-PROVIDER-INTERFACE",
                        "type": IdsmReportingModeProviderInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IDSM-REPORTING-MODE-PROVIDER-MAPPING",
                        "type": IdsmReportingModeProviderMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IDSM-TIMESTAMP-PROVIDER-INTERFACE",
                        "type": IdsmTimestampProviderInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IDSM-TIMESTAMP-PROVIDER-MAPPING",
                        "type": IdsmTimestampProviderMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IEEE-1722-ACF-BUS-PART-RAW-DATA-STREAM-CONSUMER-MAPPING",
                        "type": Ieee1722AcfBusPartRawDataStreamConsumerMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IEEE-1722-ACF-BUS-RAW-DATA-STREAM-CONSUMER-MAPPING",
                        "type": Ieee1722AcfBusRawDataStreamConsumerMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IEEE-1722-RAW-DATA-STREAM-CONSUMER-INTERFACE",
                        "type": Ieee1722RawDataStreamConsumerInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IEEE-1722-RAW-DATA-STREAM-CONSUMER-MAPPING",
                        "type": Ieee1722RawDataStreamConsumerMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IEEE-1722-RAW-DATA-STREAM-PRODUCER-INTERFACE",
                        "type": Ieee1722RawDataStreamProducerInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IEEE-1722-RAW-DATA-STREAM-PRODUCER-MAPPING",
                        "type": Ieee1722RawDataStreamProducerMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IEEE-1722-TP-AAF-CONNECTION",
                        "type": Ieee1722TpAafConnection,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IEEE-1722-TP-ACF-CONNECTION",
                        "type": Ieee1722TpAcfConnection,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IEEE-1722-TP-CONFIG",
                        "type": Ieee1722TpConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IEEE-1722-TP-CRF-CONNECTION",
                        "type": Ieee1722TpCrfConnection,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IEEE-1722-TP-ETHERNET-FRAME",
                        "type": Ieee1722TpEthernetFrame,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IEEE-1722-TP-IIDC-CONNECTION",
                        "type": Ieee1722TpIidcConnection,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IEEE-1722-TP-RVF-CONNECTION",
                        "type": Ieee1722TpRvfConnection,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IMPLEMENTATION-DATA-TYPE",
                        "type": ImplementationDataType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IMPOSITION-TIME-DEFINITION-GROUP",
                        "type": ImpositionTimeDefinitionGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "INTERFACE-MAPPING",
                        "type": InterfaceMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "INTERPOLATION-ROUTINE-MAPPING-SET",
                        "type": InterpolationRoutineMappingSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IP-IAM-REMOTE-SUBJECT",
                        "type": IpIamRemoteSubject,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IP-SEC-CONFIG-PROPS",
                        "type": IpSecConfigProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "IP-SEC-IAM-REMOTE-SUBJECT",
                        "type": IpSecIamRemoteSubject,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "J-1939-CLUSTER",
                        "type": J1939Cluster,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "J-1939-CONTROLLER-APPLICATION",
                        "type": J1939ControllerApplication,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "J-1939-DCM-I-PDU",
                        "type": J1939DcmIPdu,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "J-1939-PROTECTED-I-PDU",
                        "type": J1939ProtectedIPdu,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "J-1939-TP-CONFIG",
                        "type": J1939TpConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "KEYWORD-SET",
                        "type": KeywordSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "LIFE-CYCLE-INFO-SET",
                        "type": LifeCycleInfoSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "LIFE-CYCLE-STATE-DEFINITION-GROUP",
                        "type": LifeCycleStateDefinitionGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "LIN-CLUSTER",
                        "type": LinCluster,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "LIN-EVENT-TRIGGERED-FRAME",
                        "type": LinEventTriggeredFrame,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "LIN-SPORADIC-FRAME",
                        "type": LinSporadicFrame,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "LIN-TP-CONFIG",
                        "type": LinTpConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "LIN-UNCONDITIONAL-FRAME",
                        "type": LinUnconditionalFrame,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "LOG-AND-TRACE-INTERFACE",
                        "type": LogAndTraceInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "LOG-AND-TRACE-MESSAGE-COLLECTION-SET",
                        "type": LogAndTraceMessageCollectionSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "LT-MESSAGE-COLLECTION-TO-PORT-PROTOTYPE-MAPPING",
                        "type": LtMessageCollectionToPortPrototypeMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "MAC-SEC-BYPASSED-COMMUNICATION",
                        "type": MacSecBypassedCommunication,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "MAC-SEC-CONNECTIVITY-ASSOCIATION",
                        "type": MacSecConnectivityAssociation,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "MAC-SEC-GLOBAL-KAY-PROPS",
                        "type": MacSecGlobalKayProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "MAC-SEC-PARTICIPANT-SET",
                        "type": MacSecParticipantSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "MACHINE",
                        "type": Machine,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "MACHINE-DESIGN",
                        "type": MachineDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "MC-FUNCTION",
                        "type": McFunction,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "MC-GROUP",
                        "type": McGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "MESSAGE-TO-BYPASS-CAN-SEC-COMMUNICATION-MAPPING",
                        "type": MessageToBypassCanSecCommunicationMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "MESSAGE-TO-CAN-SEC-SECURE-CHANNEL-MAPPING",
                        "type": MessageToCanSecSecureChannelMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "MODE-DECLARATION-GROUP",
                        "type": ModeDeclarationGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "MODE-DECLARATION-MAPPING-SET",
                        "type": ModeDeclarationMappingSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "MODE-SWITCH-INTERFACE",
                        "type": ModeSwitchInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "MULTIPLEXED-I-PDU",
                        "type": MultiplexedIPdu,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "N-PDU",
                        "type": NPdu,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "NETWORK-HANDLE-PORT-MAPPING",
                        "type": NetworkHandlePortMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "NETWORK-MANAGEMENT-PORT-INTERFACE",
                        "type": NetworkManagementPortInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "NM-CONFIG",
                        "type": NmConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "NM-HANDLE-TO-FUNCTION-GROUP-STATE-MAPPING",
                        "type": NmHandleToFunctionGroupStateMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "NM-INTERACTS-WITH-SM-MAPPING",
                        "type": NmInteractsWithSmMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "NM-PDU",
                        "type": NmPdu,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "NV-BLOCK-SW-COMPONENT-TYPE",
                        "type": NvBlockSwComponentType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "NV-DATA-INTERFACE",
                        "type": NvDataInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "OS-TASK-PROXY",
                        "type": OsTaskProxy,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PARAMETER-INTERFACE",
                        "type": ParameterInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PARAMETER-SW-COMPONENT-TYPE",
                        "type": ParameterSwComponentType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PDUR-I-PDU-GROUP",
                        "type": PdurIPduGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PERSISTENCY-DEPLOYMENT-ELEMENT-TO-CRYPTO-KEY-SLOT-MAPPING",
                        "type": PersistencyDeploymentElementToCryptoKeySlotMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PERSISTENCY-DEPLOYMENT-TO-CRYPTO-KEY-SLOT-MAPPING",
                        "type": PersistencyDeploymentToCryptoKeySlotMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PERSISTENCY-DEPLOYMENT-TO-DLT-LOG-SINK-MAPPING",
                        "type": PersistencyDeploymentToDltLogSinkMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PERSISTENCY-FILE-STORAGE",
                        "type": PersistencyFileStorage,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PERSISTENCY-FILE-STORAGE-INTERFACE",
                        "type": PersistencyFileStorageInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PERSISTENCY-KEY-VALUE-STORAGE",
                        "type": PersistencyKeyValueStorage,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PERSISTENCY-KEY-VALUE-STORAGE-INTERFACE",
                        "type": PersistencyKeyValueStorageInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PERSISTENCY-PORT-PROTOTYPE-TO-FILE-STORAGE-MAPPING",
                        "type": PersistencyPortPrototypeToFileStorageMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PERSISTENCY-PORT-PROTOTYPE-TO-KEY-VALUE-STORAGE-MAPPING",
                        "type": PersistencyPortPrototypeToKeyValueStorageMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PHM-CONTRIBUTION-TO-MACHINE-MAPPING",
                        "type": PhmContributionToMachineMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PHM-HEALTH-CHANNEL-INTERFACE",
                        "type": PhmHealthChannelInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PHM-HEALTH-CHANNEL-RECOVERY-NOTIFICATION-INTERFACE",
                        "type": PhmHealthChannelRecoveryNotificationInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PHM-RECOVERY-ACTION-INTERFACE",
                        "type": PhmRecoveryActionInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PHM-SUPERVISED-ENTITY-INTERFACE",
                        "type": PhmSupervisedEntityInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PHM-SUPERVISION-RECOVERY-NOTIFICATION-INTERFACE",
                        "type": PhmSupervisionRecoveryNotificationInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PHYSICAL-DIMENSION",
                        "type": PhysicalDimension,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PHYSICAL-DIMENSION-MAPPING-SET",
                        "type": PhysicalDimensionMappingSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PLATFORM-HEALTH-MANAGEMENT-CONTRIBUTION",
                        "type": PlatformHealthManagementContribution,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PLATFORM-MODULE-ETHERNET-ENDPOINT-CONFIGURATION",
                        "type": PlatformModuleEthernetEndpointConfiguration,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PORT-INTERFACE-MAPPING-SET",
                        "type": PortInterfaceMappingSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PORT-INTERFACE-TO-DATA-TYPE-MAPPING",
                        "type": PortInterfaceToDataTypeMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PORT-PROTOTYPE-BLUEPRINT",
                        "type": PortPrototypeBlueprint,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "POSIX-GROUP",
                        "type": PosixGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "POSIX-USER",
                        "type": PosixUser,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "POST-BUILD-VARIANT-CRITERION",
                        "type": PostBuildVariantCriterion,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "POST-BUILD-VARIANT-CRITERION-VALUE-SET",
                        "type": PostBuildVariantCriterionValueSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PREDEFINED-VARIANT",
                        "type": PredefinedVariant,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PROCESS",
                        "type": Process,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PROCESS-DESIGN",
                        "type": ProcessDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PROCESS-DESIGN-TO-MACHINE-DESIGN-MAPPING",
                        "type": ProcessDesignToMachineDesignMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PROCESS-EXECUTION-ERROR",
                        "type": ProcessExecutionError,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PROCESS-TO-MACHINE-MAPPING-SET",
                        "type": ProcessToMachineMappingSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PROVIDED-SERVICE-INSTANCE-TO-SW-CLUSTER-DESIGN-P-PORT-PROTOTYPE-MAPPING",
                        "type": ProvidedServiceInstanceToSwClusterDesignPPortPrototypeMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PROVIDED-SOMEIP-SERVICE-INSTANCE",
                        "type": ProvidedSomeipServiceInstance,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "PROVIDED-USER-DEFINED-SERVICE-INSTANCE",
                        "type": ProvidedUserDefinedServiceInstance,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "RAPID-PROTOTYPING-SCENARIO",
                        "type": RapidPrototypingScenario,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "RAW-DATA-STREAM-CLIENT-INTERFACE",
                        "type": RawDataStreamClientInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "RAW-DATA-STREAM-DEPLOYMENT",
                        "type": RawDataStreamDeployment,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "RAW-DATA-STREAM-GRANT-DESIGN",
                        "type": RawDataStreamGrantDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "RAW-DATA-STREAM-SERVER-INTERFACE",
                        "type": RawDataStreamServerInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "RECOVERY-NOTIFICATION",
                        "type": RecoveryNotification,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "RECOVERY-NOTIFICATION-TO-P-PORT-PROTOTYPE-MAPPING",
                        "type": RecoveryNotificationToPPortPrototypeMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "REQUIRED-SERVICE-INSTANCE-TO-SW-CLUSTER-DESIGN-R-PORT-PROTOTYPE-MAPPING",
                        "type": RequiredServiceInstanceToSwClusterDesignRPortPrototypeMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "REQUIRED-SOMEIP-SERVICE-INSTANCE",
                        "type": RequiredSomeipServiceInstance,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "REQUIRED-USER-DEFINED-SERVICE-INSTANCE",
                        "type": RequiredUserDefinedServiceInstance,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SDG-DEF",
                        "type": SdgDef,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SEC-OC-SECURE-COM-PROPS",
                        "type": SecOcSecureComProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SECURE-COMMUNICATION-PROPS-SET",
                        "type": SecureCommunicationPropsSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SECURED-I-PDU",
                        "type": SecuredIPdu,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SECURITY-EVENT-CONTEXT-DATA-DEFINITION",
                        "type": SecurityEventContextDataDefinition,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SECURITY-EVENT-CONTEXT-MAPPING-APPLICATION",
                        "type": SecurityEventContextMappingApplication,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SECURITY-EVENT-CONTEXT-MAPPING-BSW-MODULE",
                        "type": SecurityEventContextMappingBswModule,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SECURITY-EVENT-CONTEXT-MAPPING-COMM-CONNECTOR",
                        "type": SecurityEventContextMappingCommConnector,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SECURITY-EVENT-CONTEXT-MAPPING-FUNCTIONAL-CLUSTER",
                        "type": SecurityEventContextMappingFunctionalCluster,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SECURITY-EVENT-DEFINITION",
                        "type": SecurityEventDefinition,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SECURITY-EVENT-FILTER-CHAIN",
                        "type": SecurityEventFilterChain,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SECURITY-EVENT-MAPPING",
                        "type": SecurityEventMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SECURITY-EVENT-REPORT-INSTANCE-DEFINITION",
                        "type": SecurityEventReportInstanceDefinition,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SECURITY-EVENT-REPORT-INSTANCE-VALUE",
                        "type": SecurityEventReportInstanceValue,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SECURITY-EVENT-REPORT-INTERFACE",
                        "type": SecurityEventReportInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SECURITY-EVENT-REPORT-TO-SECURITY-EVENT-DEFINITION-MAPPING",
                        "type": SecurityEventReportToSecurityEventDefinitionMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SENDER-RECEIVER-INTERFACE",
                        "type": SenderReceiverInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SENSOR-ACTUATOR-SW-COMPONENT-TYPE",
                        "type": SensorActuatorSwComponentType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SERIALIZATION-TECHNOLOGY",
                        "type": SerializationTechnology,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SERVICE-INSTANCE-COLLECTION-SET",
                        "type": ServiceInstanceCollectionSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SERVICE-INSTANCE-TO-PORT-PROTOTYPE-MAPPING",
                        "type": ServiceInstanceToPortPrototypeMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SERVICE-INSTANCE-TO-SIGNAL-MAPPING",
                        "type": ServiceInstanceToSignalMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SERVICE-INTERFACE",
                        "type": ServiceInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SERVICE-INTERFACE-EVENT-MAPPING",
                        "type": ServiceInterfaceEventMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SERVICE-INTERFACE-FIELD-MAPPING",
                        "type": ServiceInterfaceFieldMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SERVICE-INTERFACE-METHOD-MAPPING",
                        "type": ServiceInterfaceMethodMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SERVICE-INTERFACE-PEDIGREE",
                        "type": ServiceInterfacePedigree,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SERVICE-INTERFACE-TRIGGER-MAPPING",
                        "type": ServiceInterfaceTriggerMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SERVICE-PROXY-SW-COMPONENT-TYPE",
                        "type": ServiceProxySwComponentType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SERVICE-SW-COMPONENT-TYPE",
                        "type": ServiceSwComponentType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SIGNAL-SERVICE-TRANSLATION-PROPS-SET",
                        "type": SignalServiceTranslationPropsSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SM-INTERACTS-WITH-NM-MAPPING",
                        "type": SmInteractsWithNmMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SO-AD-ROUTING-GROUP",
                        "type": SoAdRoutingGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOCKET-CONNECTION-IPDU-IDENTIFIER-SET",
                        "type": SocketConnectionIpduIdentifierSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOFTWARE-CLUSTER",
                        "type": SoftwareCluster,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOFTWARE-CLUSTER-DESIGN",
                        "type": SoftwareClusterDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOFTWARE-CLUSTER-DIAGNOSTIC-DEPLOYMENT-PROPS",
                        "type": SoftwareClusterDiagnosticDeploymentProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOFTWARE-PACKAGE",
                        "type": SoftwarePackage,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOMEIP-DATA-PROTOTYPE-TRANSFORMATION-PROPS",
                        "type": SomeipDataPrototypeTransformationProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOMEIP-REMOTE-MULTICAST-CONFIG",
                        "type": SomeipRemoteMulticastConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOMEIP-REMOTE-UNICAST-CONFIG",
                        "type": SomeipRemoteUnicastConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOMEIP-SD-CLIENT-EVENT-GROUP-TIMING-CONFIG",
                        "type": SomeipSdClientEventGroupTimingConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOMEIP-SD-CLIENT-SERVICE-INSTANCE-CONFIG",
                        "type": SomeipSdClientServiceInstanceConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOMEIP-SD-SERVER-EVENT-GROUP-TIMING-CONFIG",
                        "type": SomeipSdServerEventGroupTimingConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOMEIP-SD-SERVER-SERVICE-INSTANCE-CONFIG",
                        "type": SomeipSdServerServiceInstanceConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOMEIP-SERVICE-INSTANCE-TO-MACHINE-MAPPING",
                        "type": SomeipServiceInstanceToMachineMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOMEIP-SERVICE-INTERFACE-DEPLOYMENT",
                        "type": SomeipServiceInterfaceDeployment,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOMEIP-TP-CONFIG",
                        "type": SomeipTpConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOVD-APP-DESIGN",
                        "type": SovdAppDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOVD-COMPONENT-DESIGN",
                        "type": SovdComponentDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOVD-SUB-COMPONENT-DESIGN",
                        "type": SovdSubComponentDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SOVD-SYSTEM-DESIGN",
                        "type": SovdSystemDesign,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "STARTUP-CONFIG",
                        "type": StartupConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "STATE-CLIENT-INTERFACE",
                        "type": StateClientInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "STATE-DEPENDENT-FIREWALL",
                        "type": StateDependentFirewall,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "STATE-MANAGEMENT-DIAG-TRIGGER-INTERFACE",
                        "type": StateManagementDiagTriggerInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "STATE-MANAGEMENT-EM-ERROR-INTERFACE",
                        "type": StateManagementEmErrorInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "STATE-MANAGEMENT-FUNCTION-GROUP-SWITCH-NOTIFICATION-INTERFACE",
                        "type": StateManagementFunctionGroupSwitchNotificationInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "STATE-MANAGEMENT-PHM-ERROR-INTERFACE",
                        "type": StateManagementPhmErrorInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "STD-CPP-IMPLEMENTATION-DATA-TYPE",
                        "type": StdCppImplementationDataType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SUSPEND-TO-RAM-HUB-INTERFACE",
                        "type": SuspendToRamHubInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SUSPEND-TO-RAM-HUB-MAPPING",
                        "type": SuspendToRamHubMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SUSPEND-TO-RAM-SATELLITE-INTERFACE",
                        "type": SuspendToRamSatelliteInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SUSPEND-TO-RAM-SATELLITE-MAPPING",
                        "type": SuspendToRamSatelliteMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SW-ADDR-METHOD",
                        "type": SwAddrMethod,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SW-AXIS-TYPE",
                        "type": SwAxisType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SW-BASE-TYPE",
                        "type": SwBaseType,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SW-COMPONENT-MAPPING-CONSTRAINTS",
                        "type": SwComponentMappingConstraints,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SW-RECORD-LAYOUT",
                        "type": SwRecordLayout,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SW-SYSTEMCONST",
                        "type": SwSystemconst,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SW-SYSTEMCONSTANT-VALUE-SET",
                        "type": SwSystemconstantValueSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SWC-BSW-MAPPING",
                        "type": SwcBswMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SWC-IMPLEMENTATION",
                        "type": SwcImplementation,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SWC-TIMING",
                        "type": SwcTiming,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SYNCHRONIZED-TIME-BASE-CONSUMER-INTERFACE",
                        "type": SynchronizedTimeBaseConsumerInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SYNCHRONIZED-TIME-BASE-PROVIDER-INTERFACE",
                        "type": SynchronizedTimeBaseProviderInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SYSTEM",
                        "type": System,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SYSTEM-COM-SPEC-DEFINITION-SET",
                        "type": SystemComSpecDefinitionSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SYSTEM-SIGNAL",
                        "type": SystemSignal,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SYSTEM-SIGNAL-GROUP",
                        "type": SystemSignalGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "SYSTEM-TIMING",
                        "type": SystemTiming,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TCP-OPTION-FILTER-SET",
                        "type": TcpOptionFilterSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TD-CP-SOFTWARE-CLUSTER-MAPPING-SET",
                        "type": TdCpSoftwareClusterMappingSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TIME-BASE-PROVIDER-TO-PERSISTENCY-MAPPING",
                        "type": TimeBaseProviderToPersistencyMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TIME-SYNC-PORT-PROTOTYPE-TO-TIME-BASE-MAPPING",
                        "type": TimeSyncPortPrototypeToTimeBaseMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TLS-CONNECTION-GROUP",
                        "type": TlsConnectionGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TLS-IAM-REMOTE-SUBJECT",
                        "type": TlsIamRemoteSubject,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TLS-SECURE-COM-PROPS",
                        "type": TlsSecureComProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TLV-DATA-ID-DEFINITION-SET",
                        "type": TlvDataIdDefinitionSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TRACE-SWITCH-CONFIG",
                        "type": TraceSwitchConfig,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TRANSFORMATION-PROPS-SET",
                        "type": TransformationPropsSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TRANSFORMATION-PROPS-TO-SERVICE-INTERFACE-ELEMENT-MAPPING",
                        "type": TransformationPropsToServiceInterfaceElementMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TRIGGER-INTERFACE",
                        "type": TriggerInterface,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TTCAN-CLUSTER",
                        "type": TtcanCluster,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "UCM-TO-TIME-BASE-RESOURCE-MAPPING",
                        "type": UcmToTimeBaseResourceMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "UNIT",
                        "type": Unit,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "UNIT-GROUP",
                        "type": UnitGroup,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "USER-DEFINED-CLUSTER",
                        "type": UserDefinedCluster,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "USER-DEFINED-ETHERNET-FRAME",
                        "type": UserDefinedEthernetFrame,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "USER-DEFINED-I-PDU",
                        "type": UserDefinedIPdu,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "USER-DEFINED-PDU",
                        "type": UserDefinedPdu,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "USER-DEFINED-SERVICE-INSTANCE-TO-MACHINE-MAPPING",
                        "type": UserDefinedServiceInstanceToMachineMapping,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "USER-DEFINED-SERVICE-INTERFACE-DEPLOYMENT",
                        "type": UserDefinedServiceInterfaceDeployment,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "VEHICLE-PACKAGE",
                        "type": VehiclePackage,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "VFB-TIMING",
                        "type": VfbTiming,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "VIEW-MAP-SET",
                        "type": ViewMapSet,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "XCP-PDU",
                        "type": XcpPdu,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class ArPackages:
        ar_package: list[ArPackage] = field(
            default_factory=list,
            metadata={
                "name": "AR-PACKAGE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
