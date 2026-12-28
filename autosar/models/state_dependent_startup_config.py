from __future__ import annotations

from dataclasses import dataclass, field

from .ap_application_error_subtypes_enum import ApApplicationErrorSubtypesEnum
from .boolean import Boolean
from .enter_exit_timeout import EnterExitTimeout
from .execution_dependency import ExecutionDependency
from .function_group_state_in_function_group_set_instance_ref import (
    FunctionGroupStateInFunctionGroupSetInstanceRef,
)
from .integer import Integer
from .posix_group_subtypes_enum import PosixGroupSubtypesEnum
from .process_argument import ProcessArgument
from .ref import Ref
from .resource_consumption import ResourceConsumption
from .resource_group_subtypes_enum import ResourceGroupSubtypesEnum
from .startup_config_subtypes_enum import StartupConfigSubtypesEnum
from .string import String
from .tag_with_optional_value import TagWithOptionalValue
from .termination_behavior_enum import TerminationBehaviorEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class StateDependentStartupConfig:
    """
    This meta-class defines the startup configuration for the process
    depending on a collection of machine states.

    :ivar environment_variables: This aggregation represents the
        collection of environment variables that shall be added to the
        respective Process's environment prior to launch. This
        aggregation contains a variation point although it is not
        variant. Therefore, this variation point shall not exist in
        models. See constr_2638.
    :ivar execution_dependencys: This attribute defines that all
        processes that are referenced via the ExecutionDependency shall
        be launched and shall reach a certain ProcessState before the
        referencing process is started.
    :ivar function_group_state_irefs: This represent the applicable
        functionGroupMode.
    :ivar permission_to_create_child_process: This attribute defines if
        Process is permitted to create child Processes. When setting
        this parameter to true two things should be kept in mind: 1)
        safety and security implication of this configuration, 2) the
        fact that Process will assume management responsibilities for
        child Processes (i.e. it will be responsible for terminating
        Processes that it creates).
    :ivar process_arguments: This aggregation represents the collection
        of command-line arguments applicable to the enclosing
        StateDependentStartupConfig.
    :ivar process_execution_error_ref: This reference is used to
        identify the applicable execution error.
    :ivar resource_consumption: This aggregation provides the ability to
        define resource consumption boundaries on a per-process-startup-
        config basis.
    :ivar resource_group_ref: Reference to an applicable resource group.
    :ivar scheduling_policy: This attribute represents the ability to
        define the scheduling policy for the initial thread of the
        application.
    :ivar scheduling_priority: This is the scheduling priority requested
        by the application itself.
    :ivar startup_config_ref: Reference to a reusable startup
        configuration with startup parameters.
    :ivar supplementary_group_refs: This reference identifies the
        collection of supplementary group IDs.
    :ivar termination_behavior: This attribute defines the termination
        behavior of the Process.
    :ivar timeout: This aggregation can be used to specify the timeouts
        for launching and terminating the process depending on the
        StateDependentStartupConfig.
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
        name = "STATE-DEPENDENT-STARTUP-CONFIG"

    environment_variables: (
        StateDependentStartupConfig.EnvironmentVariables | None
    ) = field(
        default=None,
        metadata={
            "name": "ENVIRONMENT-VARIABLES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    execution_dependencys: (
        StateDependentStartupConfig.ExecutionDependencys | None
    ) = field(
        default=None,
        metadata={
            "name": "EXECUTION-DEPENDENCYS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    function_group_state_irefs: (
        StateDependentStartupConfig.FunctionGroupStateIrefs | None
    ) = field(
        default=None,
        metadata={
            "name": "FUNCTION-GROUP-STATE-IREFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    permission_to_create_child_process: Boolean | None = field(
        default=None,
        metadata={
            "name": "PERMISSION-TO-CREATE-CHILD-PROCESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    process_arguments: StateDependentStartupConfig.ProcessArguments | None = (
        field(
            default=None,
            metadata={
                "name": "PROCESS-ARGUMENTS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    process_execution_error_ref: (
        StateDependentStartupConfig.ProcessExecutionErrorRef | None
    ) = field(
        default=None,
        metadata={
            "name": "PROCESS-EXECUTION-ERROR-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    resource_consumption: ResourceConsumption | None = field(
        default=None,
        metadata={
            "name": "RESOURCE-CONSUMPTION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    resource_group_ref: StateDependentStartupConfig.ResourceGroupRef | None = (
        field(
            default=None,
            metadata={
                "name": "RESOURCE-GROUP-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    scheduling_policy: String | None = field(
        default=None,
        metadata={
            "name": "SCHEDULING-POLICY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    scheduling_priority: Integer | None = field(
        default=None,
        metadata={
            "name": "SCHEDULING-PRIORITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    startup_config_ref: StateDependentStartupConfig.StartupConfigRef | None = (
        field(
            default=None,
            metadata={
                "name": "STARTUP-CONFIG-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    supplementary_group_refs: (
        StateDependentStartupConfig.SupplementaryGroupRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "SUPPLEMENTARY-GROUP-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    termination_behavior: TerminationBehaviorEnum | None = field(
        default=None,
        metadata={
            "name": "TERMINATION-BEHAVIOR",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    timeout: EnterExitTimeout | None = field(
        default=None,
        metadata={
            "name": "TIMEOUT",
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
    class EnvironmentVariables:
        tag_with_optional_value: list[TagWithOptionalValue] = field(
            default_factory=list,
            metadata={
                "name": "TAG-WITH-OPTIONAL-VALUE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ExecutionDependencys:
        execution_dependency: list[ExecutionDependency] = field(
            default_factory=list,
            metadata={
                "name": "EXECUTION-DEPENDENCY",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class FunctionGroupStateIrefs:
        function_group_state_iref: list[
            FunctionGroupStateInFunctionGroupSetInstanceRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "FUNCTION-GROUP-STATE-IREF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ProcessArguments:
        process_argument: list[ProcessArgument] = field(
            default_factory=list,
            metadata={
                "name": "PROCESS-ARGUMENT",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class ProcessExecutionErrorRef(Ref):
        dest: ApApplicationErrorSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class ResourceGroupRef(Ref):
        dest: ResourceGroupSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class StartupConfigRef(Ref):
        dest: StartupConfigSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class SupplementaryGroupRefs:
        supplementary_group_ref: list[
            StateDependentStartupConfig.SupplementaryGroupRefs.SupplementaryGroupRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "SUPPLEMENTARY-GROUP-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class SupplementaryGroupRef(Ref):
            dest: PosixGroupSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )
