from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum
from typing import ForwardRef

from spring.models.org.springframework.schema.beans import (
    Bean,
    IdentifiedType,
)
from spring.models.org.springframework.schema.beans import Ref as BeansRef

__NAMESPACE__ = "http://www.springframework.org/schema/integration"


@dataclass(kw_only=True)
class AbstractRouterType:
    """
    :ivar id: Identifies the underlying Spring bean definition which in
        case of Routers is an instance of EventDrivenConsumer or
        PollingConsumer depending on whether the Router's
        "input-channel" is a "SubscribableChannel" or "PollableChannel",
        respectively. This is an "optional" attribute.
    :ivar default_output_channel: Reference to the channel where
        Messages should be sent if channel resolution fails to return
        any channels. If no default output channel is provided, the
        router will throw an Exception.

        If you would like to silently drop those messages instead, add
        the "nullChannel" as the default output channel attribute value.
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending Messages to the target
        MessageChannels if blocking is possible (e.g. a bounded queue
        channel that is currently full). Defaults to 30 seconds to not
        block the process indefinitely.
    :ivar ignore_send_failures: If set to "true", failures to send to a
        message channel will be ignored. If set to "false", a
        MessageDeliveryException will be thrown instead, and if the
        router resolves more than one channel, any subsequent channels
        will not receive the message.

        Please be aware that when using direct channels (single
        threaded), send-failures can be caused by exceptions thrown by
        components much further down-stream.

        This attribute defaults to false.
    :ivar apply_sequence: Specify whether sequence number and size
        headers should be added to each Message. Defaults to false.
    :ivar resolution_required: Specify whether channel names must always
        be successfully resolved to existing channel instances.

        If set to 'true', a MessagingException will be raised in case
        the channel cannot be resolved. Setting this attribute to
        'false', will cause any unresolvable channels to be ignored.

        If not explicitly set, 'resolution-required' will default to
        'true'.
    """

    class Meta:
        name = "abstractRouterType"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    default_output_channel: str | None = field(
        default=None,
        metadata={
            "name": "default-output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    ignore_send_failures: bool | str | None = field(
        default=None,
        metadata={
            "name": "ignore-send-failures",
            "type": "Attribute",
        },
    )
    apply_sequence: bool | str | None = field(
        default=None,
        metadata={
            "name": "apply-sequence",
            "type": "Attribute",
        },
    )
    resolution_required: bool | str | None = field(
        default=None,
        metadata={
            "name": "resolution-required",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class AdviceChainType:
    """
    :ivar ref_or_other_element:
    :ivar synchronization_factory: Reference to an instance of
        org.springframework.integration.transaction.TransactionSynchronizationFactory
        which will return an instance of
        org.springframework.transaction.support.TransactionSynchronization
        via its create(..) method. Setting of this attribute will only
        have an affect if a Transaction advice is present in the chain.
    """

    class Meta:
        name = "adviceChainType"

    ref_or_other_element: list[AdviceChainType.Ref | object] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ref",
                    "type": ForwardRef("AdviceChainType.Ref"),
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                },
            ),
        },
    )
    synchronization_factory: str | None = field(
        default=None,
        metadata={
            "name": "synchronization-factory",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class Ref:
        bean: str = field(
            metadata={
                "type": "Attribute",
            }
        )


@dataclass(kw_only=True)
class AnnotationConfig:
    """
    Enables annotation support for Message Endpoints.
    """

    class Meta:
        name = "annotation-config"
        namespace = "http://www.springframework.org/schema/integration"

    enable_publisher: AnnotationConfig.EnablePublisher | None = field(
        default=None,
        metadata={
            "name": "enable-publisher",
            "type": "Element",
        },
    )

    @dataclass(kw_only=True)
    class EnablePublisher:
        """
        :ivar default_publisher_channel: Default output channel for the
            @Publisher annotation support.
        :ivar proxy_target_class: Indicate whether subclass-based
            (CGLIB) proxies are to be created as opposed to standard
            Java interface-based proxies.
        :ivar order: Indicate the order in which the
            'org.springframework.integration.aop.PublisherAnnotationBeanPostProcessor'
            should be applied. Defaults to
            'org.springframework.core.Ordered.LOWEST_PRECEDENCE'.
        """

        default_publisher_channel: str | None = field(
            default=None,
            metadata={
                "name": "default-publisher-channel",
                "type": "Attribute",
            },
        )
        proxy_target_class: bool | str = field(
            default=False,
            metadata={
                "name": "proxy-target-class",
                "type": "Attribute",
            },
        )
        order: int | str = field(
            default=2147483647,
            metadata={
                "type": "Attribute",
            },
        )


@dataclass(kw_only=True)
class ApplicationEventMulticaster:
    """
    Defines the ApplicationEventMulticaster to use for this
    ApplicationContext.

    The "task-executor" reference is optional. If not provided, an instance
    of ThreadPoolTaskExecutor will be created by default.

    :ivar task_executor: Provides the reference to a bean that
        implements org.springframework.core.task.TaskExecutor which is
        used when dispatching Messages to this channel's subscribers.
        Also, when using a TaskExecutor, keep in mind that any
        transaction active for the sender will NOT propagate to the
        handler invocation since the TaskExecutor dispatches to the
        handler on a separate Thread. Usually configured using the
        'task' namespace support provided by Spring (e.g.,
        <task:executor/>).
    """

    class Meta:
        name = "application-event-multicaster"
        namespace = "http://www.springframework.org/schema/integration"

    task_executor: str | None = field(
        default=None,
        metadata={
            "name": "task-executor",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ChannelInterceptor:
    """
    Allows you to define channel interceptors
    ('org.springframework.messaging.support.ChannelInterceptor'
    implementation) to be applied globally.

    :ivar any_element:
    :ivar id:
    :ivar pattern: [REQUIRED] Channel name(s) or patterns. To specify
        more than one channel use ','. A leading '!' negates the pattern
        match ('!foo*' means don't add interceptor where the name
        matches the pattern 'foo*'). For example "input*, foo, bar,
        !Foo*".
    :ivar order: [OPTIONAL] Specifies the order in which this
        interceptor will be added to the existing channel interceptors
        (if any). Negative value (e.g., -2) will signify BEFORE existing
        interceptors (if any). Positive value (e.g., 2) will signify
        AFTER existing interceptors (if any)
    :ivar ref: [OPTIONAL] points to a bean reference which implements
        this interceptor. Could also be defined as inner &lt;bean&gt;
        element.
    """

    class Meta:
        name = "channel-interceptor"
        namespace = "http://www.springframework.org/schema/integration"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    pattern: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    ref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ChannelType:
    """
    Defines a message channel.

    :ivar id:
    :ivar scope:
    :ivar datatype: Allows you to identify this channel as a Datatype
        channel and specify the type of the Message payload this channel
        accepts (e.g., datatype="java.lang.String"). A Datatype channel
        is a channel that accepts messages containing payloads of a
        certain type.
    :ivar message_converter: Used with 'datatype' to convert the message
        payload, if necessary, to one of the datatypes (in order). Note:
        only the MessageConverter.fromMessage(Message, Class) method is
        used. If the returned object is not a Message, the inbound
        headers will be copied; if the returned object is a Message, it
        is expected that the converter wil have fully populated the
        headers; no further action is performed by the channel. If null
        is returned, conversion to the next datatype (if any) will be
        attempted. Default is a 'DefaultDatatypeChannelMessageConverter'
        which, in turn, delegates to the 'integrationConversionService'
        (if present).
    """

    class Meta:
        name = "channelType"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    scope: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    datatype: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    message_converter: str | None = field(
        default=None,
        metadata={
            "name": "message-converter",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CommonClaimCheckType:
    """
    :ivar id:
    :ivar message_store: Reference to the MessageStore to be used by
        this Claim Check transformer. If not specified, the default
        reference will be to a bean named 'messageStore'.
    """

    class Meta:
        name = "commonClaimCheckType"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    message_store: object = field(
        default="messageStore",
        metadata={
            "name": "message-store",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ControlBusType:
    """
    Control bus that accepts messages in the form of SpEL expressions.

    The expressions should be provided either as Expression or String
    payloads (that can be parsed into valid Expressions) in incoming
    messages. The expressions can refer to beans in the context using the
    standard @beanName convention. The methods that will be available
    include:

    1) any that are annotated with @ManagedAttribute or @ManagedOperation
    2) Lifecycle methods
    3) get/set or shutdown methods on configurable TaskExecutors or
       TaskSchedulers

    :ivar id:
    :ivar use_registry: [DEPRECATED] The attribute is out of use since
        6.5 and 'ControlBusCommandRegistry' is always configured. Will
        be removed in the next version.
    """

    class Meta:
        name = "control-bus-type"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    use_registry: bool | None = field(
        default=None,
        metadata={
            "name": "use-registry",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class HandlerEndpointType:
    """
    Base type for Message-handling endpoints.

    :ivar id: 'id' value:

        - Identifies the underlying Spring bean definition
          (AbstractEndpoint)
        - as MessageHandler bean alias together with suffix '.handler'
    :ivar ref: A reference to a bean that implements the handler. The
        bean can be an implementation of the MessageHandler interface or
        a POJO
    :ivar method: A method defined on the bean referenced by 'ref'
        attribute
    """

    class Meta:
        name = "handlerEndpointType"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    ref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    method: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class HeaderFilterType:
    """
    :ivar header_names: Specify one or more header names (as a comma
        separated list) to be removed from the MessageHeaders of the
        Message being handled.
    :ivar pattern_match: Boolean flag that specifies whether values
        provided in 'header-names' should be treated as match patterns
        or literal values. For example header-names='foo*' would mean
        remove all headers that begin with 'foo' including the header
        named 'foo*'. However if you want to treat '*' as literal value
        setting this flag to FALSE will not perform pattern match and
        the only header that will be removed is the one that is an exact
        match.
    :ivar id:
    """

    class Meta:
        name = "header-filter-type"

    header_names: str | None = field(
        default=None,
        metadata={
            "name": "header-names",
            "type": "Attribute",
        },
    )
    pattern_match: bool | str = field(
        default=True,
        metadata={
            "name": "pattern-match",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class HeaderSubElementType:
    """
    Provides mechanism to enrich content of the message with custom message
    headers.

    When this method is going to be invoked the generated message will be
    enriched with these headers.

    :ivar name: The name of the header
    :ivar value: The value of the header. Either this or 'expression'
        must be provided.
    :ivar expression: Expression to be evaluated to produce a value for
        the header. Either this or 'value' must be provided.
    """

    class Meta:
        name = "headerSubElementType"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    value: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    expression: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class IdempotentReceiver:
    """
    Defines an
    'org.springframework.integration.handler.advice.IdempotentReceiverInterceptor'
    bean.

    :ivar id:
    :ivar endpoint: Consumer Endpoint name(s) or patterns. To specify
        more than one name(pattern) use ',' (e.g. endpoint="xxx, xxx*,
        *xxx, *xxx*, xxx*yyy"). The endpoint 'id' is used to retrieve
        the target endpoint's 'MessageHandler' bean (using its
        '.handler' suffix), for which the
        'IdempotentReceiverInterceptor' will be applied.
    :ivar selector: A 'MessageSelector' reference. Used to identify if
        the message should be accepted by the target 'MessageHandler'
        endpoint. Mutually exclusive with 'metadata-store' and
        'key-strategy' or 'key-expression'.
    :ivar metadata_store: A 'ConcurrentMetadataStore' reference. Used by
        the underlying
        'org.springframework.integration.selector.MetadataStoreSelector'.
        Mutually exclusive with 'selector'. Optional. The default
        'MetadataStoreSelector' uses an internal 'SimpleMetadataStore'
        which does not maintain state across application executions.
    :ivar key_strategy: A 'MessageProcessor' reference. Used by the
        underlying
        'org.springframework.integration.selector.MetadataStoreSelector'.
        Evaluates an 'idempotentKey' from the request Message. Mutually
        exclusive with 'selector' and 'key-expression'.
    :ivar key_expression: Expression to populate an
        'ExpressionEvaluatingMessageProcessor'. Used by the underlying
        'org.springframework.integration.selector.MetadataStoreSelector'.
        Evaluates an 'idempotentKey' using the request Message as the
        evaluation context root object. Mutually exclusive with
        'selector' and 'key-strategy'.
    :ivar value_strategy: A 'MessageProcessor' reference. Used by the
        underlying
        'org.springframework.integration.selector.MetadataStoreSelector'.
        Evaluates a 'value' for the 'idempotentKey' from the request
        Message. Mutually exclusive with 'selector' and
        'value-expression'. By default, the 'MetadataStoreSelector' uses
        the 'timestamp' message header as the Metadata 'value'.
    :ivar value_expression: Expression to populate an
        'ExpressionEvaluatingMessageProcessor'. Used by the underlying
        'org.springframework.integration.selector.MetadataStoreSelector'.
        Evaluates a 'value' for the 'idempotentKey' using the request
        Message as the evaluation context root object. Mutually
        exclusive with 'selector' and 'value-strategy'. By default, the
        'MetadataStoreSelector' uses the 'timestamp' message header as
        the Metadata 'value'.
    :ivar compare_values: A 'BiPredicate<String, String>' which is
        called if a value exists to determine whether the message should
        be accepted and the old value replaced with the new value in the
        metadata store.
    :ivar discard_channel: Identifies the channel to send a message when
        'IdempotentReceiverInterceptor' doesn't accept the message. When
        omitted, duplicate messages are forwarded to the handler with a
        'DUPLICATE_MESSAGE' header.
    :ivar throw_exception_on_rejection: Throw an exception if the
        'IdempotentReceiverInterceptor' rejects the message (default
        false). It is applied regardless of whether or not a discard
        channel is provided.
    """

    class Meta:
        name = "idempotent-receiver"
        namespace = "http://www.springframework.org/schema/integration"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    endpoint: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    selector: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    metadata_store: str | None = field(
        default=None,
        metadata={
            "name": "metadata-store",
            "type": "Attribute",
        },
    )
    key_strategy: str | None = field(
        default=None,
        metadata={
            "name": "key-strategy",
            "type": "Attribute",
        },
    )
    key_expression: object | None = field(
        default=None,
        metadata={
            "name": "key-expression",
            "type": "Attribute",
        },
    )
    value_strategy: str | None = field(
        default=None,
        metadata={
            "name": "value-strategy",
            "type": "Attribute",
        },
    )
    value_expression: object | None = field(
        default=None,
        metadata={
            "name": "value-expression",
            "type": "Attribute",
        },
    )
    compare_values: object | None = field(
        default=None,
        metadata={
            "name": "compare-values",
            "type": "Attribute",
        },
    )
    discard_channel: str | None = field(
        default=None,
        metadata={
            "name": "discard-channel",
            "type": "Attribute",
        },
    )
    throw_exception_on_rejection: str | None = field(
        default=None,
        metadata={
            "name": "throw-exception-on-rejection",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class InnerExpressionType:
    """
    :ivar key: The key for retrieving the expression from an
        ExpressionSource.
    :ivar source: The reference to an ExpressionSource.
    """

    class Meta:
        name = "innerExpressionType"

    key: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    source: str = field(
        default="expressionSource",
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class InnerGatewayType:
    """
    Defines a Messaging Gateway to be used within a chain.

    :ivar id:
    :ivar request_channel: Identifies channel the message will be sent
        to upon invocation of methods of this gateway
    :ivar request_timeout: Provides the amount of time dispatcher would
        wait to send a message. This timeout would only apply if there
        is a potential to block in the send call. For example if this
        gateway is hooked up to a Queue channel. Value is specified in
        milliseconds; it can be a simple long value or a SpEL
        expression; array variable '#args' is available.
    :ivar reply_channel: Identifies the channel to which this gateway
        will subscribe, to receive reply Messages.
    :ivar reply_timeout: Specifies how long this gateway will wait for
        the reply message before returning. The 'null' is returned if
        the gateway times out. Value is specified in milliseconds; it
        can be a simple long value or a SpEL expression; array variable
        '#args' is available. Also used for receive-only operations as
        the receive timeout.
    :ivar error_channel: Identifies channel that error messages will be
        sent to if a failure occurs in this adapter's invocation. To
        completely suppress Exceptions, provide a reference to the
        "nullChannel" here.
    """

    class Meta:
        name = "innerGatewayType"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    request_channel: str | None = field(
        default=None,
        metadata={
            "name": "request-channel",
            "type": "Attribute",
        },
    )
    request_timeout: str = field(
        default="30000",
        metadata={
            "name": "request-timeout",
            "type": "Attribute",
        },
    )
    reply_channel: str | None = field(
        default=None,
        metadata={
            "name": "reply-channel",
            "type": "Attribute",
        },
    )
    reply_timeout: str = field(
        default="30000",
        metadata={
            "name": "reply-timeout",
            "type": "Attribute",
        },
    )
    error_channel: str | None = field(
        default=None,
        metadata={
            "name": "error-channel",
            "type": "Attribute",
        },
    )


class IsolationEnumeration(StrEnum):
    DEFAULT = "DEFAULT"
    READ_UNCOMMITTED = "READ_UNCOMMITTED"
    READ_COMMITTED = "READ_COMMITTED"
    REPEATABLE_READ = "REPEATABLE_READ"
    SERIALIZABLE = "SERIALIZABLE"


class JsonResultTypeEnumeration(StrEnum):
    STRING = "STRING"
    NODE = "NODE"
    BYTES = "BYTES"


class LoadBalancerEnumeration(StrEnum):
    """
    :cvar ROUND_ROBIN: [DEFAULT] Defines a Round Robin dispatching
        strategy which allows load balancing of messages between
        multiple Message Handlers. Which message handler receives the
        message first is determined by the 'order' attribute of such
        Message Handler.
    :cvar NONE: No LoadBalancingStrategy will be used.
    """

    ROUND_ROBIN = "round-robin"
    NONE = "none"


class LoggingLevel(StrEnum):
    FATAL = "FATAL"
    ERROR = "ERROR"
    WARN = "WARN"
    INFO = "INFO"
    DEBUG = "DEBUG"
    TRACE = "TRACE"


@dataclass(kw_only=True)
class Management:
    """
    :ivar default_logging_enabled: Set false, to disable all main-path
        debug logging for components that implement
        'IntegrationManagement' (channels, message handlers etc). For
        high-volume environments avoiding calls to
        'isDebuggingEnabled()` can improve performance.
    """

    class Meta:
        name = "management"
        namespace = "http://www.springframework.org/schema/integration"

    default_logging_enabled: object | None = field(
        default=None,
        metadata={
            "name": "default-logging-enabled",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class MappingExceptionTypeChannelType:
    """
    :ivar exception_type: The exception type of the payload that this
        mapping will match, e.g. 'java.lang.IllegalArgumentException'
    :ivar channel: The channel the matching message will be send to.
    """

    class Meta:
        name = "mappingExceptionTypeChannelType"

    exception_type: str | None = field(
        default=None,
        metadata={
            "name": "exception-type",
            "type": "Attribute",
        },
    )
    channel: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class MappingTypeChannelType:
    """
    :ivar type_value: The type of the payload that this mapping will
        match, e.g. 'java.lang.String' or 'java.lang.Integer'
    :ivar channel: The channel the matching message will be send to.
    """

    class Meta:
        name = "mappingTypeChannelType"

    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    channel: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class MappingValueChannelType:
    """
    :ivar value: A value of the evaluation token that will be mapped to
        a channel reference (e.g., mapping value='foo'
        channel='myChannel')
    :ivar channel: A reference to a bean that defines a Message Channel
        (e.g., mapping value='foo' channel='myChannel')
    """

    class Meta:
        name = "mappingValueChannelType"

    value: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    channel: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class MessageHistory:
    """
    Will register a Message History writer which will track the message
    history.

    There can only be one Message History writer per ApplicationContext
    hierarchy. See also @EnableMessageHistory annotation.

    :ivar tracked_components: The list of component name patterns you
        want to track (e.g., tracked-components="inputChannel, out*,
        *Channel, *Service")
    """

    class Meta:
        name = "message-history"
        namespace = "http://www.springframework.org/schema/integration"

    tracked_components: str = field(
        default="*",
        metadata={
            "name": "tracked-components",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class OutboundChannelAdapterTypeChain:
    class Meta:
        name = "outboundChannelAdapterTypeChain"

    other_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class PriorityQueueType:
    """
    Defines a queue with priority-ordering for message reception.

    :ivar capacity: Capacity for this queue. Default capacity is 0 which
        means this queue will accumulate as many messages as available
        resources allow.
    :ivar comparator: Allows you to specify the reference to the bean
        which implements java.util.Comparator&lt;Message&lt;?&gt;&gt;
        interface and provides logic based on which Messages will be
        prioritized. Not allowed if 'message-store' is set.
    :ivar message_store: A reference to a bean that implements
        'org.springframework.integration.store.PriorityCapableChannelMessageStore'.
        A message store that supports priority in a manner defined by
        the store. When set, the underlying channel will be a
        'QueueChannel' that delegates to a 'MessageGroupQueue' backed by
        the store. Not allowed if 'comparator' is set.
    """

    class Meta:
        name = "priorityQueueType"

    capacity: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    comparator: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    message_store: str | None = field(
        default=None,
        metadata={
            "name": "message-store",
            "type": "Attribute",
        },
    )


class PropagationEnumeration(StrEnum):
    REQUIRED = "REQUIRED"
    SUPPORTS = "SUPPORTS"
    MANDATORY = "MANDATORY"
    REQUIRES_NEW = "REQUIRES_NEW"
    NOT_SUPPORTED = "NOT_SUPPORTED"
    NEVER = "NEVER"
    NESTED = "NESTED"


@dataclass(kw_only=True)
class PropertySubElementType:
    """
    Sub-element type for the 'enricher' element.

    :ivar null_result_expression: The expression to be evaluated, when
        the underlying enricher sub-flow returns null. The evaluation
        context root object is requestMessage.
    :ivar name: The name of the property on the target payload. Please
        be aware that this value is a SpEL expression, also. For
        example, if your payload is represented by a 'java.util.Map',
        you can add new Map entries using the 'name' attribute, e.g.
        name='foo' would add a new Map entry with key 'foo'.
    :ivar value: The value of the property. Either this or 'expression'
        must be provided.
    :ivar expression: Expression to be evaluated to produce a value for
        the property. Either this or 'value' must be provided.
    :ivar type_value: The fully qualified class name of the header
        value's expected type. Allowed only in case of 'value'
        attribute.
    """

    class Meta:
        name = "propertySubElementType"

    null_result_expression: str | None = field(
        default=None,
        metadata={
            "name": "null-result-expression",
            "type": "Attribute",
        },
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    value: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    expression: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class PseudoTransactionalType:
    """
    :ivar on_success_expression: Expression to be evaluated when no
        exception is thrown (<pseudo-transactional/>), or after the
        transaction commits (<transactional/>). The #root variable of
        the expression evaluation is the original message; a
        BeanResolver is also available.
    :ivar on_success_result_channel: Channel where the result (if any)
        from the evaluation of the on-success-expression is sent. The
        message sent is the original message, enhanced with a
        'dispositionResult' header containing the result, or an
        Exception, if the evaluation failed. Default: nullChannel.
    :ivar on_failure_expression: Expression to be evaluated when an
        exception is thrown (<pseudo-transactional/>), or after the
        transaction rolls back (<transactional/>). The #root variable of
        the expression evaluation is the original message; a
        BeanResolver is also available.
    :ivar on_failure_result_channel: Channel where the result (if any)
        from the evaluation of the on-failure-expression is sent. The
        message sent is the original message, enhanced with a
        'dispositionResult' header containing the result, or an
        Exception, if the evaluation failed. Default: nullChannel.
    :ivar send_timeout: A timeout used when sending expression
        evaluation results to the success or failure channels. Only
        applies if the channel can block on a send, such as a
        limited-capacity QueueChannel that is currently full.
    """

    class Meta:
        name = "pseudoTransactionalType"

    on_success_expression: object | None = field(
        default=None,
        metadata={
            "name": "on-success-expression",
            "type": "Attribute",
        },
    )
    on_success_result_channel: object | None = field(
        default=None,
        metadata={
            "name": "on-success-result-channel",
            "type": "Attribute",
        },
    )
    on_failure_expression: object | None = field(
        default=None,
        metadata={
            "name": "on-failure-expression",
            "type": "Attribute",
        },
    )
    on_failure_result_channel: object | None = field(
        default=None,
        metadata={
            "name": "on-failure-result-channel",
            "type": "Attribute",
        },
    )
    send_timeout: object | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class PublishingInterceptor:
    """
    Defines a MessagePublishingInterceptor which allows you to generate
    messages as a by-product of method invocations on Spring configured
    components.

    :ivar method:
    :ivar id:
    :ivar default_channel: Specifies default-channel to publish messages
    """

    class Meta:
        name = "publishing-interceptor"
        namespace = "http://www.springframework.org/schema/integration"

    method: list[PublishingInterceptor.Method] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    default_channel: str = field(
        default="nullChannel",
        metadata={
            "name": "default-channel",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class Method:
        header: list[PublishingInterceptor.Method.Header] = field(
            default_factory=list,
            metadata={
                "type": "Element",
            },
        )
        pattern: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
            },
        )
        payload: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
            },
        )
        channel: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
            },
        )

        @dataclass(kw_only=True)
        class Header:
            name: str = field(
                metadata={
                    "type": "Attribute",
                }
            )
            value: str | None = field(
                default=None,
                metadata={
                    "type": "Attribute",
                },
            )
            expression: str | None = field(
                default=None,
                metadata={
                    "type": "Attribute",
                },
            )


@dataclass(kw_only=True)
class QueueType:
    """
    Defines a queue for messages.

    If 'capacity' is specified, it will be a bounded queue. A custom Queue
    implementation can be injected using the 'ref' attribute.

    :ivar capacity: Capacity for this queue. Default capacity is 0 which
        means this queue will accumulate as many messages as available
        resources allow. This attribute is mutually exclusive with the
        "message-store" and "ref" attributes (only one can be
        specified).
    :ivar message_store: Reference to a MessageGroupStore that can be
        used to buffer the messages. If a message store is specified
        then it will store messages for this channel with a correlation
        key equal to the channel name. If you need more control over the
        correlation key (e.g. two channels in the same application share
        a name), then you need to look to the queue implementation
        itself and provide an explicit instance via the "ref" attribute,
        or else maybe the message store has a way to specify a region or
        similar additional tag for messages. This attribute is mutually
        exclusive with the "capacity" and "ref" attributes (only one can
        be specified).
    :ivar ref: Reference to a Queue that can be used to buffer the
        messages. This attribute is mutually exclusive with the
        "capacity" and "message-store" attributes (only one can be
        specified).
    """

    class Meta:
        name = "queueType"

    capacity: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    message_store: str | None = field(
        default=None,
        metadata={
            "name": "message-store",
            "type": "Attribute",
        },
    )
    ref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class RecipientSelectorExpressionChannelType:
    """
    :ivar selector_expression: An expression to be evaluated to
        determine if this recipient should be included in the recipient
        list for a given input Message. The evaluation result of the
        expression must be a boolean. If this attribute is not defined,
        the channel will always be among the list of recipients.
    :ivar channel: The channel (recepient) that the message will be send
        to.
    """

    class Meta:
        name = "recipientSelectorExpressionChannelType"

    selector_expression: str | None = field(
        default=None,
        metadata={
            "name": "selector-expression",
            "type": "Attribute",
        },
    )
    channel: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class ReferenceHeaderType:
    """
    :ivar ref: Reference to be associated with the given header name.
    :ivar method: Name of a method to be invoked on the referenced
        target object.
    :ivar overwrite: Boolean value to indicate whether this header value
        should overwrite an existing header value for the same name.
    """

    class Meta:
        name = "referenceHeaderType"

    ref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    method: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    overwrite: bool | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class RendezvousQueueType:
    """
    Defines a rendezvous queue where a sender will block until the receiver
    arrives or vice-versa.
    """

    class Meta:
        name = "rendezvousQueueType"


@dataclass(kw_only=True)
class RetryAdviceType:
    """
    A convenient way of defining a MessageHandlerRetryAdvice.

    Uses a RetryPolicy and an optional Exponential or Fixed BackOffPolicy.
    Default is no back off.

    :ivar fixed_back_off_or_exponential_back_off:
    :ivar max_retries: The maximum number of retries to invoke a failing
        handler. Default 3.
    :ivar recovery_channel: A MessageChannel to receive the message
        after retries are exhausted. The default is to not recover and
        throw the exception.
    :ivar send_timeout: A timeout applied when sending to the
        'recovery-channel'. Only applies if the recovery channel can
        block (such as a bounded QueueChannel that is full).
    """

    class Meta:
        name = "retryAdviceType"

    fixed_back_off_or_exponential_back_off: (
        RetryAdviceType.FixedBackOff
        | RetryAdviceType.ExponentialBackOff
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "fixed-back-off",
                    "type": ForwardRef("RetryAdviceType.FixedBackOff"),
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "exponential-back-off",
                    "type": ForwardRef("RetryAdviceType.ExponentialBackOff"),
                    "namespace": "http://www.springframework.org/schema/integration",
                },
            ),
        },
    )
    max_retries: str = field(
        default="3",
        metadata={
            "name": "max-retries",
            "type": "Attribute",
        },
    )
    recovery_channel: str | None = field(
        default=None,
        metadata={
            "name": "recovery-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class FixedBackOff:
        """
        Defines a fixed back off policy.

        :ivar interval: The interval in milliseconds between attempts.
            Default 1000.
        """

        interval: str = field(
            default="1000",
            metadata={
                "type": "Attribute",
            },
        )

    @dataclass(kw_only=True)
    class ExponentialBackOff:
        """
        Defines an exponential back off policy.

        :ivar initial: The interval in milliseconds between the first
            and second attempts. Default 100.
        :ivar multiplier: The previous interval is multiplied by this to
            determine the next interval, but also see 'maximum'. Default
            2.0.
        :ivar maximum: The maximum interval in milliseconds between
            attempts; caps an interval calculated using the multiplier.
            Default 30000.
        :ivar jitter: The jitter value to apply for each interval,
            leading to random milliseconds to be subtracted or added and
            resulting in a value between 'interval - jitter' and
            'interval + jitter' but never below initialInterval or above
            maxInterval. If a 'multiplier' is specified, it is applied
            to the jitter value as well.
        """

        initial: str = field(
            default="100",
            metadata={
                "type": "Attribute",
            },
        )
        multiplier: str = field(
            default="2.0",
            metadata={
                "type": "Attribute",
            },
        )
        maximum: str = field(
            default="30000",
            metadata={
                "type": "Attribute",
            },
        )
        jitter: str = field(
            default="0",
            metadata={
                "type": "Attribute",
            },
        )


@dataclass(kw_only=True)
class SelectorType:
    """
    Provides a MessageSelector reference.

    If a method attribute is set the referred bean doesn't need to
    implement the MessageSelector interface.
    """

    class Meta:
        name = "selectorType"

    ref: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    method: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class SpelFunction:
    """
    Defines a bean for the
    'org.springframework.integration.config.SpelFunctionFactoryBean'.

    :ivar id: Specifies the name of the SpEL function.
    :ivar class_value: The fully qualified class name where to find the
        static method for SpEL function.
    :ivar method: The method signature in the form
        'methodName[([arg_list])]', where 'arg_list' is an optional,
        comma-separated list of fully-qualified type names.
    """

    class Meta:
        name = "spel-function"
        namespace = "http://www.springframework.org/schema/integration"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    class_value: str = field(
        metadata={
            "name": "class",
            "type": "Attribute",
        }
    )
    method: str = field(
        metadata={
            "type": "Attribute",
        }
    )


class TimeUnitEnumeration(StrEnum):
    MILLISECONDS = "MILLISECONDS"
    SECONDS = "SECONDS"


@dataclass(kw_only=True)
class TransactionSynchronizationFactory:
    """
    Allows you to configure
    org.springframework.integration.transaction.DefaultTransactionSynchronizationFactory
    This implementation of
    org.springframework.integration.transaction.TransactionSynchronizationFactory
    allows you to configure SpEL expressions, with their execution being
    coordinated (synchronized) with a transaction - see
    {TransactionSynchronization}.

    Expressions for before-commit, after.-commit, and after-rollback are
    supported, together with a channel for each where the evaluation result
    (if any) will be sent. For each sub-element you can specify
    'expression' and/or 'channel' attributes. If only the 'channel'
    attribute is present the received Message will be sent there as part of
    a particular synchronization scenario. If only the 'expression'
    attribute is present and the result of an expression is a non-Null
    value, a Message with the result as the payload will be generated and
    sent to a default channel (NullChannel) and will appear in the logs. If
    you want the evaluation result to go to a specific channel add a
    'channel' attribute. If the result of an expression is null or void, no
    Message will be generated.
    """

    class Meta:
        name = "transaction-synchronization-factory"
        namespace = "http://www.springframework.org/schema/integration"

    before_commit: TransactionSynchronizationFactory.BeforeCommit | None = (
        field(
            default=None,
            metadata={
                "name": "before-commit",
                "type": "Element",
            },
        )
    )
    after_commit: TransactionSynchronizationFactory.AfterCommit | None = field(
        default=None,
        metadata={
            "name": "after-commit",
            "type": "Element",
        },
    )
    after_rollback: TransactionSynchronizationFactory.AfterRollback | None = (
        field(
            default=None,
            metadata={
                "name": "after-rollback",
                "type": "Element",
            },
        )
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )

    @dataclass(kw_only=True)
    class BeforeCommit:
        """
        :ivar expression: SpEL expression to be executed as part of
            Transaction synchronization
        :ivar channel: Reference to a MessageChannel where the result or
            an expression or received Message wil be sent.
        """

        expression: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
            },
        )
        channel: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
            },
        )

    @dataclass(kw_only=True)
    class AfterCommit:
        """
        :ivar expression: SpEL expression to be executed as part of
            Transaction synchronization
        :ivar channel: Reference to a MessageChannel where the result or
            an expression or received Message wil be sent.
        """

        expression: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
            },
        )
        channel: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
            },
        )

    @dataclass(kw_only=True)
    class AfterRollback:
        """
        :ivar expression: SpEL expression to be executed as part of
            Transaction synchronization
        :ivar channel: Reference to a MessageChannel where the result or
            an expression or received Message wil be sent.
        """

        expression: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
            },
        )
        channel: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
            },
        )


class VotingStrategyEnumeration(StrEnum):
    ALL = "ALL"
    ANY = "ANY"
    MAJORITY = "MAJORITY"
    MAJORITY_OR_TIE = "MAJORITY_OR_TIE"


@dataclass(kw_only=True)
class WireTapType:
    """
    Defines a Wire Tap Channel Interceptor.

    :ivar id:
    :ivar channel:
    :ivar selector: A reference to a bean in the Application Context
        which implements MessageSelector that must accept a message for
        it to be sent to the intercepting channel. Mutually exclusive
        with 'selector-expression'.
    :ivar selector_expression: A boolean expression evaluated against
        the message to determine whether it should sent to the
        intercepting channel. Mutually exclusive with 'selector'.
    :ivar timeout: The timeout for sending the message to the
        intercepting channel
    """

    class Meta:
        name = "wireTapType"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    channel: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    selector: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    selector_expression: str | None = field(
        default=None,
        metadata={
            "name": "selector-expression",
            "type": "Attribute",
        },
    )
    timeout: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ChainElementsGroupRecipientListRouter(AbstractRouterType):
    """
    :ivar recipient: An expression to be evaluated to determine if this
        recipient should be included in the recipient list for a given
        input Message. The evaluation result of the expression must be a
        boolean. If this attribute is not defined, the channel will
        always be among the list of recipients.
    """

    class Meta:
        global_type = False

    recipient: list[RecipientSelectorExpressionChannelType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )


@dataclass(kw_only=True)
class ChannelInterceptorsType:
    """
    Defines a list of interceptors.

    Each element may be a ChannelInterceptor, ref, or inner-bean.
    """

    class Meta:
        name = "channelInterceptorsType"

    ref_or_wire_tap_or_other_element: list[
        ChannelInterceptorsType.Ref | WireTapType | object
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ref",
                    "type": ForwardRef("ChannelInterceptorsType.Ref"),
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "wire-tap",
                    "type": WireTapType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class Ref:
        """
        :ivar bean: Reference to a bean in this Application Context that
            implements ChannelInterceptor
        """

        bean: object = field(
            metadata={
                "type": "Attribute",
            }
        )


@dataclass(kw_only=True)
class ClaimCheckInTypeChain(CommonClaimCheckType):
    class Meta:
        name = "claimCheckInTypeChain"


@dataclass(kw_only=True)
class CommonClaimCheckOutType(CommonClaimCheckType):
    """
    :ivar remove_message: If set to 'true' the Message will be removed
        from the MessageStore by this transformer. Useful when Message
        can be 'claimed' only once. DEFAULT is 'false'.
    """

    class Meta:
        name = "commonClaimCheckOutType"

    remove_message: bool | str = field(
        default=False,
        metadata={
            "name": "remove-message",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CommonExceptionTypeRouterType(AbstractRouterType):
    class Meta:
        name = "commonExceptionTypeRouterType"


@dataclass(kw_only=True)
class CommonHeaderValueRouterType(AbstractRouterType):
    """
    :ivar header_name: Name of the header whose value will be used to
        route messages.
    """

    class Meta:
        name = "commonHeaderValueRouterType"

    header_name: str | None = field(
        default=None,
        metadata={
            "name": "header-name",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CommonPayloadTypeRouterType(AbstractRouterType):
    class Meta:
        name = "commonPayloadTypeRouterType"


@dataclass(kw_only=True)
class CommonRouterType(AbstractRouterType):
    """
    :ivar ref: The "ref" attribute references the bean name of a custom
        Router implementation. Typically that implementation will be a
        simple POJO, but it may extend AbstractMessageRouter.

        Provide the "method" attribute as well to clarify which method
        should be invoked, Alternatively, the "ref" attribute may point
        to an instance that contains the @Router annotation on one of
        its methods.

        Instead of using the "ref" attribute you may also provide the
        custom Router implementation as an inner bean definition.

        However, keep in mind that using both the "ref" attribute and an
        inner handler definition in the same Router configuration is not
        allowed, as it creates an ambiguous condition, and an Exception
        will be thrown.

        Additionally, instead of using "ref" and "method" at all, you
        can use the "expression" attribute (see description below).
    :ivar method: When implementing a custom Router using a plain POJO
        the "ref" attribute may be combined with an explicit method name
        using the "method" attribute.

        The referenced method may return either a MessageChannel or a
        String type. Additionally, the method may return either a single
        value or a collection. If a collection is returned, the reply
        message will be sent to multiple channels.

        Specifying a "method" attribute applies the same behavior as
        when using the @Router annotation on a single method within the
        object pointed to by the "ref".
    :ivar expression_attribute: SpEL Expression to be evaluated at
        runtime. Allows you to implement simple computations without
        implementing a custom POJO router. Generally, the SpEL
        expression is evaluated and the result is mapped to a channel
        using "mapping" sub-elements.

        However, if no "mapping" sub-element is present, the SpEL
        Expression will evaluate to a channel name directly.

        A SpEL expression may also return a Collection. Whenever the
        expression returns multiple channel values the Message will be
        forwarded to each channel.

        Note that SpEL supports bean-references within expressions using
        the @ sign. This enables more sophisticated mapping of Message
        content to method arguments, e.g.:
        expression="@someBean.someMethod(payload.foo, headers.bar)"
    """

    class Meta:
        name = "commonRouterType"

    ref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    method: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    expression_attribute: str | None = field(
        default=None,
        metadata={
            "name": "expression",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Converter:
    """
    Allows you to register Converters (implementation of the Converter
    interface) that will be automatically registered with the
    ConversionService.

    ConversionService itself does not have to be explicitly defined since
    the default ConversionService will be registered under the name
    'integrationConversionService' unless bean with this name is already
    registered.

    :ivar bean:
    :ivar ref: [OPTIONAL] points to a bean reference which implements
        this Converter. Could also be defined as inner &lt;bean&gt;
        element.
    """

    class Meta:
        name = "converter"
        namespace = "http://www.springframework.org/schema/integration"

    bean: Bean | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/beans",
        },
    )
    ref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class DispatcherType:
    """
    Defines the dispatching configuration for a non-buffering channel (i.e.
    one without a queue).

    :ivar load_balancer_ref: A reference to a bean that implements the
        'org.springframework.integration.dispatcher.LoadBalancingStrategy'.
        This attribute is mutually exclusive with 'load-balancer'.
    :ivar load_balancer: Defines a load-balancing strategy for the
        channel's dispatcher. The default is a round-robin load
        balancer. This attribute is mutually exclusive with
        'load-balancer-ref'.
    :ivar failover: Specifies whether this dispatcher has failover
        enabled. By default, failover will be enabled. Set this to
        'false' to disable it. When enabled and message delivery to the
        primary Message Handler fails, an attempt will be made to
        deliver the message to the next handler and so on... Primary,
        secondary etc... is determined by the load-balancing strategy in
        use (e.g. round-robin). If no load-balancer strategy is
        configured, the order will be fixed in a sequence determined by
        the 'order' attribute on the Message Handlers (or the @Ordered
        annotation on adapted methods).
    :ivar task_executor: Provides the reference to a bean that
        implements org.springframework.core.task.TaskExecutor which is
        used when dispatching Messages to this channel's subscribers.
        Also, when using a TaskExecutor, keep in mind that any
        transaction active for the sender will NOT propagate to the
        handler invocation since the TaskExecutor dispatches to the
        handler on a separate Thread. Usually configured using the
        'task' namespace support provided by Spring (e.g.,
        <task:executor/>).
    :ivar max_subscribers: Specifies the maximum subscribers allowed on
        this channel; defaults to Integer.MAX_VALUE, unless a
        'channelInitializer' bean has previously been declared, with a
        different default.
    """

    class Meta:
        name = "dispatcherType"

    load_balancer_ref: str | None = field(
        default=None,
        metadata={
            "name": "load-balancer-ref",
            "type": "Attribute",
        },
    )
    load_balancer: LoadBalancerEnumeration | str | None = field(
        default=None,
        metadata={
            "name": "load-balancer",
            "type": "Attribute",
        },
    )
    failover: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    task_executor: str | None = field(
        default=None,
        metadata={
            "name": "task-executor",
            "type": "Attribute",
        },
    )
    max_subscribers: str | None = field(
        default=None,
        metadata={
            "name": "max-subscribers",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Gateway:
    """
    Defines a Messaging Gateway -
    'org.springframework.integration.gateway.GatewayProxyFactoryBean'.

    :ivar default_header: Provides a mechanism to enrich the message
        with custom message headers. These default headers are created
        for all methods on the service-interface (unless overridden by a
        specific method element).
    :ivar method: Provides mechanism to define method per channel
        mappings for this gateway
    :ivar id:
    :ivar service_interface: The name of the interface which will be
        exposed by this gateway.
    :ivar default_payload_expression: An expression that will be used to
        generate the payload for all methods in the service interface
        unless explicitly overridden by a method declaration. Variables
        include #args, #gatewayMethod; a bean resolver is also
        available, enabling expressions like "@someBean(#args)".
    :ivar default_request_channel: Identifies default channel the
        messages will be sent to upon invocation of methods of this
        gateway
    :ivar default_reply_channel: Identifies default channel this gateway
        will subscribe to to receive reply Messages, which will then be
        converted to the return type of the method signature.
    :ivar error_channel: Identifies a channel that error messages will
        be sent to if a failure occurs in this gateway's invocation. If
        no "error-channel" reference is provided, this gateway will
        propagate Exceptions to the caller. To completely suppress
        Exceptions, provide a reference to the "nullChannel" here.
    :ivar default_request_timeout: Provides the amount of time
        dispatcher would wait to send a message. This timeout would only
        apply if there is a potential to block in the send call. For
        example if this gateway is hooked up to a Queue channel. Value
        is specified in milliseconds; it can be a simple long value or a
        SpEL expression; array variable #args is available.
    :ivar default_reply_timeout: Allows you to specify how long this
        gateway will wait for the reply message before returning. The
        'null' is returned if the gateway times out. Value is specified
        in milliseconds; it can be a simple long value or a SpEL
        expression; array variable #args is available. Also used for
        receive-only operations as the receive timeout.
    :ivar async_executor: Provide a reference to an implementation of
        java.util.concurrent.Executor to use for any of the interface
        methods that have a Future or ListenableFuture return type. This
        Executor will only be used for those async methods; the sync
        methods will be invoked on the caller's thread. By default, a
        SimpleAsyncTaskExecutor is used. Most executors return a
        FutureTask or FutureListenableTask respectively but a custom
        executor can return any Future. If the method return type is not
        compatible with the executor the flow will run on the caller's
        thread and the flow must return an appropriate Future. Finally,
        you can disable the gateway async handling by setting this
        attribute to "". This allows the downstream flow to return a
        Future that would otherwise have been compatible with the
        default executor.
    :ivar mapper: An MethodArgsMessageMapper to map the method arguments
        to a Message. When this is provided, no payload-expressions or
        headers are allowed; the custom mapper is responsible for
        creating the message.
    :ivar proxy_default_methods: Indicate if default methods on the
        interface should be proxied as well. If an explicit Gateway
        annotation is present on method it is proxied independently of
        this option. Note: default methods in JDK classes (such as
        'Function') can be proxied, but cannot be invoked via
        'MethodHandle' by an internal Java security restriction for
        'MethodHandle.Lookup'.
    """

    class Meta:
        name = "gateway"
        namespace = "http://www.springframework.org/schema/integration"

    default_header: list[HeaderSubElementType] = field(
        default_factory=list,
        metadata={
            "name": "default-header",
            "type": "Element",
        },
    )
    method: list[Gateway.Method] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    service_interface: str | None = field(
        default=None,
        metadata={
            "name": "service-interface",
            "type": "Attribute",
        },
    )
    default_payload_expression: str | None = field(
        default=None,
        metadata={
            "name": "default-payload-expression",
            "type": "Attribute",
        },
    )
    default_request_channel: str | None = field(
        default=None,
        metadata={
            "name": "default-request-channel",
            "type": "Attribute",
        },
    )
    default_reply_channel: str | None = field(
        default=None,
        metadata={
            "name": "default-reply-channel",
            "type": "Attribute",
        },
    )
    error_channel: str | None = field(
        default=None,
        metadata={
            "name": "error-channel",
            "type": "Attribute",
        },
    )
    default_request_timeout: str = field(
        default="30000",
        metadata={
            "name": "default-request-timeout",
            "type": "Attribute",
        },
    )
    default_reply_timeout: str = field(
        default="30000",
        metadata={
            "name": "default-reply-timeout",
            "type": "Attribute",
        },
    )
    async_executor: str | None = field(
        default=None,
        metadata={
            "name": "async-executor",
            "type": "Attribute",
        },
    )
    mapper: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    proxy_default_methods: bool | str = field(
        default=False,
        metadata={
            "name": "proxy-default-methods",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class Method:
        """
        :ivar header: Provides a mechanism to enrich the message with
            custom message headers. When this method is invoked, the
            generated message will be enriched with these headers.
        :ivar name: The name of the method
        :ivar payload_expression: Expression that should be evaluated to
            generate the payload.
        :ivar request_channel: Identifies channel the message will be
            sent to upon invocation of this method
        :ivar reply_channel: Identifies the channel to which this
            gateway will subscribe, to receive reply Messages. The reply
            Message will then be converted to the return type of the
            method signature.
        :ivar request_timeout: Provides the amount of time dispatcher
            would wait to send a message. This timeout would only apply
            if there is a potential to block in the send call. For
            example if this gateway is hooked up to a Queue channel.
            Value is specified in milliseconds.
        :ivar reply_timeout: Allows you to specify how long this gateway
            will wait for the reply message before returning. 'null' is
            returned if the gateway times out. Value is specified in
            milliseconds.
        """

        header: list[HeaderSubElementType] = field(
            default_factory=list,
            metadata={
                "type": "Element",
            },
        )
        name: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
            },
        )
        payload_expression: str | None = field(
            default=None,
            metadata={
                "name": "payload-expression",
                "type": "Attribute",
            },
        )
        request_channel: str | None = field(
            default=None,
            metadata={
                "name": "request-channel",
                "type": "Attribute",
            },
        )
        reply_channel: str | None = field(
            default=None,
            metadata={
                "name": "reply-channel",
                "type": "Attribute",
            },
        )
        request_timeout: str = field(
            default="30000",
            metadata={
                "name": "request-timeout",
                "type": "Attribute",
            },
        )
        reply_timeout: str = field(
            default="30000",
            metadata={
                "name": "reply-timeout",
                "type": "Attribute",
            },
        )


@dataclass(kw_only=True)
class HandlerRetryAdvice(RetryAdviceType):
    class Meta:
        name = "handler-retry-advice"
        namespace = "http://www.springframework.org/schema/integration"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class HandlerAdviceChainType:
    class Meta:
        name = "handlerAdviceChainType"

    ref_or_other_element_or_retry_advice: list[
        HandlerAdviceChainType.Ref | RetryAdviceType | object
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ref",
                    "type": ForwardRef("HandlerAdviceChainType.Ref"),
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "retry-advice",
                    "type": RetryAdviceType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class Ref:
        bean: str = field(
            metadata={
                "type": "Attribute",
            }
        )


@dataclass(kw_only=True)
class HandlerType(IdentifiedType):
    """
    Base type for Message Handlers.

    :ivar ref: A reference to a bean that implements the handler. The
        bean can be an implementation of the MessageHandler interface or
        a POJO
    :ivar method: A method defined on the bean referenced by 'ref'
        attribute
    """

    class Meta:
        name = "handlerType"

    ref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    method: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class HeaderFilter(HeaderFilterType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.transformer.HeaderFilter' to remove
    values defined in the MessageHeaders.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "header-filter"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class LoggingChannelAdapterTypeChain(OutboundChannelAdapterTypeChain):
    """
    :ivar level: Specify the log level.
    :ivar logger_name: Provide a name for the logger. This is useful
        when there are multiple logging Channel Adapters configured, and
        you would like to differentiate them within the actual log. By
        default the logger name will be the fully qualified class name
        of the LoggingHandler implementation.
    :ivar expression: Provide a SpEL expression to be evaluated against
        the Message as the root object. For example, the default
        behavior is equivalent to an expression of "payload", or an
        expression may evaluate against the payload itself
        ("payload.address.city") or headers ("headers.foo"). This
        attribute and the 'log-full-message' attribute are mutually
        exclusive. See the documentation on the 'log-full-message'
        attribute for more information.
    :ivar log_full_message: Specify whether to log the full message.
        This attribute and the 'expression' attribute are mutually
        exclusive. Setting this to true is equivalent to setting an
        expression value of "#root" since the Message is the root object
        against which the expression will be evaluated. If no
        'expression' is provided, and this value is false (the default),
        only the payload will be logged.
    """

    class Meta:
        name = "loggingChannelAdapterTypeChain"

    level: LoggingLevel | str = field(
        default=LoggingLevel.INFO,
        metadata={
            "type": "Attribute",
        },
    )
    logger_name: str | None = field(
        default=None,
        metadata={
            "name": "logger-name",
            "type": "Attribute",
        },
    )
    expression: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    log_full_message: object | None = field(
        default=None,
        metadata={
            "name": "log-full-message",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class MethodInvokingChannelAdapterTypeChain(OutboundChannelAdapterTypeChain):
    """
    :ivar ref: A reference to a bean defined in the application context.
    :ivar method: A method defined on the bean referenced by 'ref'
        attribute
    :ivar expression: SpEL expression to be evaluated for each triggered
        execution. The result of the evaluation will be passed as the
        payload of the Message that is sent to the MessageChannel.
    """

    class Meta:
        name = "methodInvokingChannelAdapterTypeChain"

    ref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    method: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    expression: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ReferenceOrValueHeaderType(ReferenceHeaderType):
    """
    Provides a header value for the given header name.

    Requires exactly one of the 'ref', 'value', or 'expression' attributes.
    The 'type' attribute allows for the specification of the expected type
    when using a 'value' or 'expression', but it is optional. Also for a
    header value one of 'bean', 'script' or 'expression' sub-elements can
    be defined, but they are mutually exclusive with the attributes defined
    above.

    :ivar other_element_or_expression:
    :ivar value: Literal value to be associated with the given header
        name.
    :ivar expression_attribute: Expression to be evaluated at runtime to
        determine the header value. The EvaluationContext will include
        variables for 'payload' and 'headers'.
    :ivar type_value: The fully qualified class name of the header
        value's expected type.
    """

    class Meta:
        name = "referenceOrValueHeaderType"

    other_element_or_expression: InnerExpressionType | object | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "expression",
                    "type": InnerExpressionType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                },
            ),
        },
    )
    value: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    expression_attribute: str | None = field(
        default=None,
        metadata={
            "name": "expression",
            "type": "Attribute",
        },
    )
    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Selector(SelectorType):
    class Meta:
        name = "selector"
        namespace = "http://www.springframework.org/schema/integration"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class SelectorChain:
    """
    Defines a MessageSelector chain.

    :ivar selector_or_selector_chain:
    :ivar id:
    :ivar voting_strategy: Enumeration with values that match the
        MessageSelectorChain.VotingStrategy enum.
    """

    class Meta:
        name = "selector-chain"
        namespace = "http://www.springframework.org/schema/integration"

    selector_or_selector_chain: list[SelectorType | SelectorChain] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "selector",
                    "type": SelectorType,
                },
                {
                    "name": "selector-chain",
                    "type": ForwardRef("SelectorChain"),
                },
            ),
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    voting_strategy: VotingStrategyEnumeration | str = field(
        default=VotingStrategyEnumeration.ALL,
        metadata={
            "name": "voting-strategy",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class SpelPropertyAccessors:
    """
    Allows you to register PropertyAccessors (implementation of the
    PropertyAccessor interface) that will be automatically registered with
    the SpEL EvaluationContext.

    Note, the 'id' attribute of the bean definition below is required.
    """

    class Meta:
        name = "spel-property-accessors"
        namespace = "http://www.springframework.org/schema/integration"

    index_accessors: SpelPropertyAccessors.IndexAccessors | None = field(
        default=None,
        metadata={
            "name": "index-accessors",
            "type": "Element",
        },
    )
    bean_or_ref: list[Bean | BeansRef] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "bean",
                    "type": Bean,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
                {
                    "name": "ref",
                    "type": BeansRef,
                    "namespace": "http://www.springframework.org/schema/beans",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class IndexAccessors:
        bean_or_ref: list[Bean | BeansRef] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "bean",
                        "type": Bean,
                        "namespace": "http://www.springframework.org/schema/beans",
                    },
                    {
                        "name": "ref",
                        "type": BeansRef,
                        "namespace": "http://www.springframework.org/schema/beans",
                    },
                ),
                "min_occurs": 1,
            },
        )


@dataclass(kw_only=True)
class TransactionalType:
    """
    :ivar transaction_manager: The bean name of the
        PlatformTransactionManager to use.
    :ivar propagation: The transaction propagation behavior.
    :ivar isolation: The transaction isolation level.
    :ivar timeout: The transaction timeout value (in seconds).
    :ivar read_only: Is this transaction read-only?
    :ivar synchronization_factory: Reference to an instance of
        org.springframework.integration.transaction.TransactionSynchronizationFactory
        which will return an instance of
        org.springframework.transaction.support.TransactionSynchronization
        via its create(..) method.
    """

    class Meta:
        name = "transactionalType"

    transaction_manager: str = field(
        default="transactionManager",
        metadata={
            "name": "transaction-manager",
            "type": "Attribute",
        },
    )
    propagation: PropagationEnumeration | str = field(
        default=PropagationEnumeration.REQUIRED,
        metadata={
            "type": "Attribute",
        },
    )
    isolation: IsolationEnumeration | str = field(
        default=IsolationEnumeration.DEFAULT,
        metadata={
            "type": "Attribute",
        },
    )
    timeout: str = field(
        default="-1",
        metadata={
            "type": "Attribute",
        },
    )
    read_only: str = field(
        default="false",
        metadata={
            "name": "read-only",
            "type": "Attribute",
        },
    )
    synchronization_factory: str | None = field(
        default=None,
        metadata={
            "name": "synchronization-factory",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class WireTap(WireTapType):
    """
    Defines a 'org.springframework.integration.channel.interceptor.WireTap'
    bean.

    :ivar pattern: [REQUIRED] Channel name(s) or patterns. To specify
        more than one channel use ',' (e.g.,
        channel-name-pattern="input*, foo, bar")
    :ivar order: [OPTIONAL] Specifies the order in which this
        interceptor will be added to the existing channel interceptors
        (if any). Negative value (e.g., -2) will signify BEFORE existing
        interceptors (if any). Positive value (e.g., 2) will signify
        AFTER existing interceptors (if any)
    """

    class Meta:
        name = "wire-tap"
        namespace = "http://www.springframework.org/schema/integration"

    pattern: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class BasePollerType:
    """
    Defines the configuration metadata for a poller.

    :ivar transactional_or_advice_chain:
    :ivar fixed_delay: Fixed delay trigger (decimal for time unit or
        Duration string).
    :ivar ref: Allows this poller to reference another instance of a
        top-level poller. [IMPORTANT] - This attribute is only allowed
        on inner poller definitions. Defining this attribute on a
        top-level poller definition will result in a configuration
        exception.
    :ivar fixed_rate: Fixed rate trigger (decimal for time unit or
        Duration string).
    :ivar initial_delay: Periodic trigger initial delay (decimal for
        time unit or Duration string).
    :ivar time_unit: The java.util.concurrent.TimeUnit enum value. This
        can ONLY be used in combination with the 'fixed-delay' or
        'fixed-rate' attributes. If combined with either 'cron' or a
        'trigger' reference attribute, it will cause a failure. The
        minimal supported granularity for a PeriodicTrigger is
        MILLISECONDS. Therefore, the only available options are
        MILLISECONDS and SECONDS. If this value is not provided, then
        any 'fixed-delay' or 'fixed-rate' value will be interpreted as
        MILLISECONDS by default. Basically this enum provides a
        convenience for SECONDS-based interval trigger values. For
        hourly, daily, and monthly settings, consider using a 'cron'
        trigger instead.
    :ivar cron: Cron trigger.
    :ivar trigger:
    :ivar receive_timeout: Only applies to polling consumers - the time
        the poll thread will wait after the trigger for a new message to
        arrive. Defaults to 1000 (1 second). For polled inbound channel
        adapters, whether or not the polling thread blocks is dependent
        on the message source implementation.
    :ivar max_messages_per_poll: The maximum number of messages that
        will be produced for each poll. Defaults to infinity (indicated
        by -1) for polling consumers, and 1 for polled inbound channel
        adapters.
    :ivar task_executor:
    :ivar error_channel: Identifies channel that error messages will be
        sent to if a failure occurs in this poller's invocation. To
        completely suppress Exceptions, provide a reference to the
        "nullChannel" here.
    """

    class Meta:
        name = "basePollerType"

    transactional_or_advice_chain: (
        TransactionalType | AdviceChainType | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "transactional",
                    "type": TransactionalType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "advice-chain",
                    "type": AdviceChainType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
            ),
        },
    )
    fixed_delay: str | None = field(
        default=None,
        metadata={
            "name": "fixed-delay",
            "type": "Attribute",
        },
    )
    ref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fixed_rate: str | None = field(
        default=None,
        metadata={
            "name": "fixed-rate",
            "type": "Attribute",
        },
    )
    initial_delay: str | None = field(
        default=None,
        metadata={
            "name": "initial-delay",
            "type": "Attribute",
        },
    )
    time_unit: TimeUnitEnumeration | str | None = field(
        default=None,
        metadata={
            "name": "time-unit",
            "type": "Attribute",
        },
    )
    cron: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    trigger: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    receive_timeout: str | None = field(
        default=None,
        metadata={
            "name": "receive-timeout",
            "type": "Attribute",
        },
    )
    max_messages_per_poll: str | None = field(
        default=None,
        metadata={
            "name": "max-messages-per-poll",
            "type": "Attribute",
        },
    )
    task_executor: str | None = field(
        default=None,
        metadata={
            "name": "task-executor",
            "type": "Attribute",
        },
    )
    error_channel: str | None = field(
        default=None,
        metadata={
            "name": "error-channel",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Channel(ChannelType):
    """
    Defines a Point-to-Point MessageChannel.

    See 'PointToPointChannelParser' source code for 'MessageChannel'
    implementations.

    :ivar choice:
    :ivar interceptors: A list of ChannelInterceptor instances whose
        preSend and postSend methods will be applied to this channel.
        Note that the preReceive and postReceive methods have no effect
        for a SubscribableChannel instance.
    :ivar fixed_subscriber: When true, only one subscriber is allowed;
        the subscriber must be available at context initialization time,
        and will be subscribed during bean initialization rather than
        when being started; 'auto-startup="false"' will take no effect
        on a subscriber to this channel, the subscriber will always be
        "started". The subscriber cannot be stopped. When true, no sub
        elements are allowed; 'datatype' is not allowed;
        'message-converter' is not allowed. Default: false.
    """

    class Meta:
        name = "channel"
        namespace = "http://www.springframework.org/schema/integration"

    choice: (
        QueueType
        | PriorityQueueType
        | RendezvousQueueType
        | DispatcherType
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "queue",
                    "type": QueueType,
                },
                {
                    "name": "priority-queue",
                    "type": PriorityQueueType,
                },
                {
                    "name": "rendezvous-queue",
                    "type": RendezvousQueueType,
                },
                {
                    "name": "dispatcher",
                    "type": DispatcherType,
                },
            ),
        },
    )
    interceptors: ChannelInterceptorsType | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    fixed_subscriber: bool | str = field(
        default=False,
        metadata={
            "name": "fixed-subscriber",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ClaimCheckOutTypeChain(CommonClaimCheckOutType):
    class Meta:
        name = "claimCheckOutTypeChain"


@dataclass(kw_only=True)
class DelayerType:
    """
    :ivar expression_or_transactional_or_advice_chain:
    :ivar default_delay: Specify the default delay in milliseconds. This
        value can be set to 0 if the only Messages that should be
        delayed are those with a particular expression evaluation
        result.
    :ivar expression_attribute: Specify the SpEL expression that
        evaluates to the delay value in milliseconds, or a
        java.util.Date.
    :ivar ignore_expression_failures: Specify whether Exceptions thrown
        by 'expression' evaluation should be ignored (only logged). In
        this case case the delayer will fall back to the to the
        'default-delay'. Default behaviour. If this attribute is
        specified as 'false', any 'expression' evaluation Exception will
        be thrown to the caller without falling back to the to the
        'default-delay'.
    :ivar scheduler: Provide a reference to the TaskScheduler instance
        to which this endpoint should delegate when scheduling the
        sending of delayed Messages. If not provided, the default
        scheduler registered in the ApplicationContext
        {ThreadPoolTaskScheduler} will be used.
    :ivar message_store: Provide a reference to the MessageStore
        instance that should be used to store Messages while awaiting
        the delay.
    :ivar id:
    """

    class Meta:
        name = "delayer-type"

    expression_or_transactional_or_advice_chain: (
        InnerExpressionType | TransactionalType | AdviceChainType | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "expression",
                    "type": InnerExpressionType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "transactional",
                    "type": TransactionalType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "advice-chain",
                    "type": AdviceChainType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
            ),
        },
    )
    default_delay: str | None = field(
        default=None,
        metadata={
            "name": "default-delay",
            "type": "Attribute",
        },
    )
    expression_attribute: str | None = field(
        default=None,
        metadata={
            "name": "expression",
            "type": "Attribute",
        },
    )
    ignore_expression_failures: str = field(
        default="true",
        metadata={
            "name": "ignore-expression-failures",
            "type": "Attribute",
        },
    )
    scheduler: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    message_store: str | None = field(
        default=None,
        metadata={
            "name": "message-store",
            "type": "Attribute",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class ExceptionTypeRouterTypeChain(CommonExceptionTypeRouterType):
    """
    :ivar mapping: Element defines the rules for this router to map the
        exception type of the payload to the corresponding channel.
        (e.g. <int:mapping
        exception-type='java.lang.NullPointerException'
        channel='npeChannel'/>)

        The most specific matching exception type is determined by
        navigating the hierarchy of 'exception causes' (e.g.,
        payload.getCause()).
    """

    class Meta:
        name = "exceptionTypeRouterTypeChain"

    mapping: list[MappingExceptionTypeChannelType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class HeaderValueRouterTypeChain(CommonHeaderValueRouterType):
    """
    :ivar mapping: Defines mapping rules for this router (e.g., mapping
        value='foo' channel='myChannel')
    """

    class Meta:
        name = "headerValueRouterTypeChain"

    mapping: list[MappingValueChannelType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )


@dataclass(kw_only=True)
class PayloadTypeRouterTypeChain(CommonPayloadTypeRouterType):
    """
    :ivar mapping: Element defines the rules for this router to map the
        type of a payload to the corresponding channel. (e.g.,
        <int:mapping value='java.lang.String' channel='stringChannel'/>)
    """

    class Meta:
        name = "payloadTypeRouterTypeChain"

    mapping: list[MappingTypeChannelType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class PublishSubscribeChannel(ChannelType):
    """
    Defines a
    'org.springframework.integration.channel.PublishSubscribeChannel' that
    broadcasts messages to its subscribers.

    :ivar interceptors: A list of ChannelInterceptor instances whose
        preSend and postSend methods will be applied to this channel.
        Note that the preReceive and postReceive methods have no effect
        for a SubscribableChannel instance.
    :ivar task_executor: Provides the reference to a bean that
        implements org.springframework.core.task.TaskExecutor which is
        used when dispatching Messages to this channel's subscribers.
        Also, when using a TaskExecutor, keep in mind that any
        transaction active for the sender will NOT propagate to the
        handler invocation since the TaskExecutor dispatches to the
        handler on a separate Thread. Usually configured using the
        'task' namespace support provided by Spring (e.g.,
        <task:executor/>).
    :ivar error_handler: Provides reference to a bean that implements
        org.springframework.util.ErrorHandler and provides a strategy
        for handling errors. This is especially useful for handling
        errors that occur during asynchronous execution of tasks that
        have been submitted to a TaskScheduler, where it may not be
        possible to throw the error to the original caller.
    :ivar ignore_failures: Specify whether Exceptions thrown by any
        subscribed handler should be ignored (only logged).
    :ivar apply_sequence: Specify whether the sequence size, sequence
        number, and correlation id headers should be set on Messages
        that are sent through this channel.
    :ivar min_subscribers: Specifies the minimum subscribers required to
        be subscribed to this channel; if the minimum number of
        subscribers receive the message, the send is deemed to be
        successful (returns true). Defaults to 0.
    :ivar require_subscribers: Indicates if this channel may ignore or
        not a message when there are no subscribers.
    :ivar max_subscribers: Specifies the maximum subscribers allowed on
        this channel; defaults to Integer.MAX_VALUE, unless a
        'channelInitializer' bean has previously been declared, with a
        different default.
    """

    class Meta:
        name = "publish-subscribe-channel"
        namespace = "http://www.springframework.org/schema/integration"

    interceptors: ChannelInterceptorsType | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    task_executor: str | None = field(
        default=None,
        metadata={
            "name": "task-executor",
            "type": "Attribute",
        },
    )
    error_handler: str | None = field(
        default=None,
        metadata={
            "name": "error-handler",
            "type": "Attribute",
        },
    )
    ignore_failures: str = field(
        default="false",
        metadata={
            "name": "ignore-failures",
            "type": "Attribute",
        },
    )
    apply_sequence: str = field(
        default="false",
        metadata={
            "name": "apply-sequence",
            "type": "Attribute",
        },
    )
    min_subscribers: str | None = field(
        default=None,
        metadata={
            "name": "min-subscribers",
            "type": "Attribute",
        },
    )
    require_subscribers: bool | str = field(
        default=False,
        metadata={
            "name": "require-subscribers",
            "type": "Attribute",
        },
    )
    max_subscribers: str | None = field(
        default=None,
        metadata={
            "name": "max-subscribers",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class RouterTypeChain(CommonRouterType):
    """
    :ivar expression: You can use SpEL Expressions to implement simple
        computations. Generally a SpEL expression is evaluated and the
        result is either a channel name or alternatively the result can
        be mapped to a channel using the 'mapping' sub-element.

        The SpEL expression can return a Collection, effectively making
        this Router a Dynamic Recipient List Router. Whenever the
        expression returns multiple channel values the Message will be
        forwarded to each channel.
    :ivar mapping: Defines mapping rules for this router (e.g., mapping
        value='foo' channel='myChannel')
    :ivar other_element:
    """

    class Meta:
        name = "routerTypeChain"

    expression: InnerExpressionType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    mapping: list[MappingValueChannelType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    other_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class UserDefinedHeaderType(ReferenceOrValueHeaderType):
    """
    Defines a Message Header with a literal value or object reference.

    :ivar name: Name of the header to be added.
    """

    class Meta:
        name = "userDefinedHeaderType"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class ControlBus(ControlBusType):
    """
    Defines a bean for the
    'org.springframework.integration.config.ExpressionControlBusFactoryBean'.

    :ivar poller:
    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "control-bus"
        namespace = "http://www.springframework.org/schema/integration"

    poller: BasePollerType | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Delayer(DelayerType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.handler.DelayHandler' that passes a
    Message to the output-channel after a delay.

    The delay may be dynamically determined by evaluating an expression
    (such as a Message header) or fallback to the 'default-delay' of this
    endpoint.

    :ivar poller:
    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "delayer"
        namespace = "http://www.springframework.org/schema/integration"

    poller: BasePollerType | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class EnricherType:
    """
    :ivar poller:
    :ivar property: Each property sub-element provides the name of a
        property (via the required 'name' attribute). That property
        should be settable on the target payload instance. Exactly one
        of the 'value' or 'expression' attributes must be provided as
        well. The former for a literal value to set, and the latter for
        a SpEL expression to be evaluated. The root object of the
        evaluation context is the Message that was returned from the
        flow initiated by this enricher.
    :ivar header: Each header sub-element provides the name of a message
        header (via the required 'name' attribute). Exactly one of the
        'value' or 'expression' attributes must be provided as well. The
        former for a literal value to set, and the latter for a SpEL
        expression to be evaluated. The root object of the evaluation
        context is the Message that was returned from the flow initiated
        by this enricher.
    :ivar transactional:
    :ivar request_handler_advice_chain:
    :ivar request_channel: Channel to which a Message will be sent to
        get the data to use for enrichment. This attribute is optional.
        Not specifying a 'request-channel' is useful in situations,
        where only static values shall be used for enrichment using the
        'property' sub-element.
    :ivar reply_channel: Channel where a reply Message is expected. This
        is optional; typically the auto-generated temporary reply
        channel is sufficient.
    :ivar error_channel: Used when exceptions occur in a downstream flow
        and allows the error handling flow to return an alternative
        object to use for enrichment. If no "error-channel" reference is
        provided, this enricher will propagate Exceptions to the caller.
    :ivar request_timeout: Set the timeout value for sending request
        messages in milliseconds. If not explicitly configured, the
        default is one second.
    :ivar reply_timeout: Set the timeout value for receiving reply
        messages in milliseconds. If not explicitly configured, the
        default is one second.
    :ivar requires_reply: If you specify a 'request-channel' you can
        optionally set the 'requires-reply' attribute as well. If you
        set this attribute to 'true', a reply must return a non-null
        value.

        For example, you dispatch a message to the request-channel
        (backed by a 'QueueChannel'). If the reply does not return
        within the specified 'replyTimeout', then the reply message will
        end up being Null.

        By setting 'requires-reply' to 'true', a
        'ReplyRequiredException' will be raised for null reply messages.
        If 'requires-reply' is set to false, those messages are silently
        dropped.

        This attribute defaults to 'true', if not specified.
    :ivar should_clone_payload: Boolean value indicating whether any
        payload that implements Cloneable should be cloned prior to
        sending the Message to the request channel for acquiring the
        enriching data. The cloned version would be used as the target
        payload for the ultimate reply.

        If the payload does NOT implement 'Cloneable', then setting this
        attribute to 'true' has NO effect.

        Default is false.
    :ivar request_payload_expression: By default the original message's
        payload will be used as payload that will be send to the
        request-channel. By specifying a SpEL expression as value for
        the 'request-payload-expression' attribute, a subset of the
        original payload, a header value or any other resolvable SpEL
        expression can be used as the basis for the payload, that will
        be sent to the request-channel.

        For the Expression evaluation the full message is available as
        the 'root object'.

        For instance the following SpEL expressions (among others) are
        possible:

        - payload.foo
        - headers.foobar
        - new java.util.Date()
        - 'foo' + 'bar'

        If more sophisticated logic is required (e.g. changing the
        message headers etc.) please use additional downstream
        transformers.
    :ivar id:
    """

    class Meta:
        name = "enricher-type"

    poller: BasePollerType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    property: list[PropertySubElementType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    header: list[EnricherType.Header] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    transactional: TransactionalType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    request_handler_advice_chain: HandlerAdviceChainType | None = field(
        default=None,
        metadata={
            "name": "request-handler-advice-chain",
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    request_channel: str | None = field(
        default=None,
        metadata={
            "name": "request-channel",
            "type": "Attribute",
        },
    )
    reply_channel: str | None = field(
        default=None,
        metadata={
            "name": "reply-channel",
            "type": "Attribute",
        },
    )
    error_channel: str | None = field(
        default=None,
        metadata={
            "name": "error-channel",
            "type": "Attribute",
        },
    )
    request_timeout: str | None = field(
        default=None,
        metadata={
            "name": "request-timeout",
            "type": "Attribute",
        },
    )
    reply_timeout: str | None = field(
        default=None,
        metadata={
            "name": "reply-timeout",
            "type": "Attribute",
        },
    )
    requires_reply: bool | str = field(
        default=True,
        metadata={
            "name": "requires-reply",
            "type": "Attribute",
        },
    )
    should_clone_payload: bool | str | None = field(
        default=None,
        metadata={
            "name": "should-clone-payload",
            "type": "Attribute",
        },
    )
    request_payload_expression: str | None = field(
        default=None,
        metadata={
            "name": "request-payload-expression",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class Header(PropertySubElementType):
        """
        :ivar overwrite: Boolean value to indicate whether this header
            value should overwrite an existing header value. Unlike the
            Header Enricher, this attribute is 'true' by default,
            similar to the 'property' attribute.
        """

        overwrite: bool | str = field(
            default=True,
            metadata={
                "type": "Attribute",
            },
        )


@dataclass(kw_only=True)
class ExpressionOrInnerEndpointDefinitionAware(HandlerEndpointType):
    """
    :ivar choice:
    :ivar expression_attribute: A SpEL expression to be evaluated
        against the input Message as its root object.
    :ivar requires_reply: If set to 'true', a reply must return a
        non-null value. By setting 'requires-reply' to 'true', a
        'ReplyRequiredException' will be raised for null reply messages.
        If 'requires-reply' is set to false, those messages are silently
        dropped. This attribute defaults to 'true' for 'transformer'.
    """

    class Meta:
        name = "expressionOrInnerEndpointDefinitionAware"

    choice: list[
        BasePollerType
        | InnerExpressionType
        | TransactionalType
        | HandlerAdviceChainType
        | object
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "poller",
                    "type": BasePollerType,
                    "namespace": "http://www.springframework.org/schema/integration",
                    "max_occurs": 3,
                },
                {
                    "name": "expression",
                    "type": InnerExpressionType,
                    "namespace": "http://www.springframework.org/schema/integration",
                    "max_occurs": 3,
                },
                {
                    "name": "transactional",
                    "type": TransactionalType,
                    "namespace": "http://www.springframework.org/schema/integration",
                    "max_occurs": 3,
                },
                {
                    "name": "request-handler-advice-chain",
                    "type": HandlerAdviceChainType,
                    "namespace": "http://www.springframework.org/schema/integration",
                    "max_occurs": 3,
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                    "max_occurs": 3,
                },
            ),
            "max_occurs": 3,
        },
    )
    expression_attribute: str | None = field(
        default=None,
        metadata={
            "name": "expression",
            "type": "Attribute",
        },
    )
    requires_reply: bool | str | None = field(
        default=None,
        metadata={
            "name": "requires-reply",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ExpressionOrInnerEndpointDefinitionAwareNoAdviceChain(
    HandlerEndpointType
):
    """
    :ivar poller_or_expression_or_other_element:
    :ivar expression_attribute: A SpEL expression to be evaluated
        against the input Message as its root object.
    """

    class Meta:
        name = "expressionOrInnerEndpointDefinitionAwareNoAdviceChain"

    poller_or_expression_or_other_element: list[
        BasePollerType | InnerExpressionType | object
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "poller",
                    "type": BasePollerType,
                    "namespace": "http://www.springframework.org/schema/integration",
                    "max_occurs": 2,
                },
                {
                    "name": "expression",
                    "type": InnerExpressionType,
                    "namespace": "http://www.springframework.org/schema/integration",
                    "max_occurs": 2,
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                    "max_occurs": 2,
                },
            ),
            "max_occurs": 2,
        },
    )
    expression_attribute: str | None = field(
        default=None,
        metadata={
            "name": "expression",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class HeaderEnricherType:
    """
    :ivar choice:
    :ivar default_overwrite: Specify the default boolean value for
        whether to overwrite existing header values. This will only take
        effect for sub-elements that do not provide their own
        'overwrite' attribute. If the 'default-overwrite' attribute is
        not provided, then the specified header values will NOT
        overwrite any existing ones with the same header names.
    :ivar should_skip_nulls: Specify whether null values, such as might
        be returned from an expression evaluation, should be skipped.
        The default value is true. Set this to false if a null value
        should trigger removal of the corresponding header instead.
    :ivar ref: Reference to an Object to be invoked for header values.
        The 'method' attribute is required along with this.
    :ivar method: Method to be invoked on the referenced Object as
        specified by the 'ref' attribute. The method should return a Map
        with String-typed keys.
    :ivar id:
    """

    class Meta:
        name = "header-enricher-type"

    choice: list[
        HeaderEnricherType.ReplyChannel
        | HeaderEnricherType.HeaderChannelsToString
        | HeaderEnricherType.ErrorChannel
        | HeaderEnricherType.CorrelationId
        | HeaderEnricherType.ExpirationDate
        | HeaderEnricherType.Priority
        | HeaderEnricherType.RoutingSlip
        | UserDefinedHeaderType
        | BasePollerType
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "reply-channel",
                    "type": ForwardRef("HeaderEnricherType.ReplyChannel"),
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "header-channels-to-string",
                    "type": ForwardRef(
                        "HeaderEnricherType.HeaderChannelsToString"
                    ),
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "error-channel",
                    "type": ForwardRef("HeaderEnricherType.ErrorChannel"),
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "correlation-id",
                    "type": ForwardRef("HeaderEnricherType.CorrelationId"),
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "expiration-date",
                    "type": ForwardRef("HeaderEnricherType.ExpirationDate"),
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "priority",
                    "type": ForwardRef("HeaderEnricherType.Priority"),
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "routing-slip",
                    "type": ForwardRef("HeaderEnricherType.RoutingSlip"),
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "header",
                    "type": UserDefinedHeaderType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "poller",
                    "type": BasePollerType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
            ),
        },
    )
    default_overwrite: bool | str | None = field(
        default=None,
        metadata={
            "name": "default-overwrite",
            "type": "Attribute",
        },
    )
    should_skip_nulls: bool | str | None = field(
        default=None,
        metadata={
            "name": "should-skip-nulls",
            "type": "Attribute",
        },
    )
    ref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    method: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class HeaderChannelsToString:
        """
        :ivar time_to_live_expression: Overrides the header channel
            registry default 'reaperDelay' - specifies the minimum time
            that the mapping will remain in the registry, in
            milliseconds.
        """

        time_to_live_expression: str | None = field(
            default=None,
            metadata={
                "name": "time-to-live-expression",
                "type": "Attribute",
            },
        )

    @dataclass(kw_only=True)
    class RoutingSlip:
        value: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
            },
        )
        overwrite: bool | str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
            },
        )

    @dataclass(kw_only=True)
    class ReplyChannel(ReferenceOrValueHeaderType):
        pass

    @dataclass(kw_only=True)
    class ErrorChannel(ReferenceOrValueHeaderType):
        pass

    @dataclass(kw_only=True)
    class CorrelationId(ReferenceOrValueHeaderType):
        pass

    @dataclass(kw_only=True)
    class ExpirationDate(ReferenceOrValueHeaderType):
        pass

    @dataclass(kw_only=True)
    class Priority(ReferenceOrValueHeaderType):
        pass


@dataclass(kw_only=True)
class InboundChannelAdapter:
    """
    Defines a Polling Channel Adapter for the
    'org.springframework.integration.endpoint.MethodInvokingMessageSource',
    or
    'org.springframework.integration.endpoint.ExpressionEvaluatingMessageSource'
    or
    'org.springframework.integration.scripting.ScriptExecutingMessageSource'
    that receives from a MessageSource and sends to a MessageChannel.

    Note, when using the 'expression' attribute, or 'expression' or
    'script' sub-element, there is not yet a root Message object and
    therefore the 'payload' and 'headers' properties are not available in
    the expression or script.

    :ivar poller_or_expression_or_other_element:
    :ivar header:
    :ivar ref: A reference to a bean defined in the application context.
    :ivar method: A method defined on the bean referenced by 'ref'
        attribute
    :ivar expression_attribute: SpEL expression to be evaluated for each
        triggered execution. The result of the evaluation will be passed
        as the payload of the Message that is sent to the
        MessageChannel.
    :ivar id:
    :ivar channel: Identifies channel attached to this adapter.
        Depending on the type of the adapter this channel could be the
        receiving channel (e.g., outbound-channel-adapter) or channel
        where messages will be sent to by this adapter (e.g.,
        inbound-channel-adapter).
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    :ivar send_timeout: Maximum amount of time in milliseconds to wait
        when sending a message to the channel if such channel may block.
        For example, a Queue Channel can block until space is available
        if its maximum capacity has been reached.
    """

    class Meta:
        name = "inbound-channel-adapter"
        namespace = "http://www.springframework.org/schema/integration"

    poller_or_expression_or_other_element: list[
        BasePollerType | InnerExpressionType | object
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "poller",
                    "type": BasePollerType,
                },
                {
                    "name": "expression",
                    "type": InnerExpressionType,
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                },
            ),
            "max_occurs": 2,
        },
    )
    header: list[HeaderSubElementType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    ref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    method: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    expression_attribute: str | None = field(
        default=None,
        metadata={
            "name": "expression",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    channel: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    send_timeout: str = field(
        default="30000",
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class InnerEndpointDefinitionAware(HandlerEndpointType):
    class Meta:
        name = "innerEndpointDefinitionAware"

    poller_or_other_element: list[BasePollerType | object] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "poller",
                    "type": BasePollerType,
                    "namespace": "http://www.springframework.org/schema/integration",
                    "max_occurs": 2,
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                    "max_occurs": 2,
                },
            ),
            "max_occurs": 2,
        },
    )


@dataclass(kw_only=True)
class OutboundChannelAdapterType:
    """
    :ivar poller_or_request_handler_advice_chain_or_other_element:
    :ivar id:
    :ivar channel: Identifies channel attached to this adapter.
        Depending on the type of the adapter this channel could be the
        receiving channel (e.g., outbound-channel-adapter) or channel
        where messages will be sent to by this adapter (e.g.,
        inbound-channel-adapter).
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    """

    class Meta:
        name = "outboundChannelAdapterType"

    poller_or_request_handler_advice_chain_or_other_element: list[
        BasePollerType | HandlerAdviceChainType | object
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "poller",
                    "type": BasePollerType,
                    "namespace": "http://www.springframework.org/schema/integration",
                    "max_occurs": 3,
                },
                {
                    "name": "request-handler-advice-chain",
                    "type": HandlerAdviceChainType,
                    "namespace": "http://www.springframework.org/schema/integration",
                    "max_occurs": 3,
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                    "max_occurs": 3,
                },
            ),
            "max_occurs": 3,
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    channel: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    order: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Poller(BasePollerType):
    """
    Defines a top-level poller -
    'org.springframework.integration.scheduling.PollerMetadata'.
    """

    class Meta:
        name = "poller"
        namespace = "http://www.springframework.org/schema/integration"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    default: bool | str = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ResourceInboundChannelAdapter:
    """
    Defines a Polling Channel Adapter for the
    'org.springframework.integration.resource.ResourceRetrievingMessageSource'
    that receives Resource(s) and sends them to a MessageChannel identified
    via 'channel' attribute.

    :ivar poller:
    :ivar id: Component identifier
    :ivar channel: Channel where Message will be sent to
    :ivar filter: Reference to the implementation of
        org.springframework.integration.util.CollectionFilter.
    :ivar pattern: Location pattern expression (e.g., "/**/*.txt")
    :ivar pattern_resolver: Reference to a
        org.springframework.core.io.support.ResourcePatternResolver.
    :ivar send_timeout: Maximum amount of time in milliseconds to wait
        when sending a message to the channel if such channel may block.
        For example, a Queue Channel can block until space is available
        if its maximum capacity has been reached.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "resource-inbound-channel-adapter"
        namespace = "http://www.springframework.org/schema/integration"

    poller: BasePollerType = field(
        metadata={
            "type": "Element",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    channel: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    filter: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    pattern: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    pattern_resolver: str | None = field(
        default=None,
        metadata={
            "name": "pattern-resolver",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Barrier:
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.aggregator.BarrierMessageHandler' that
    suspends a thread until a corresponding release message is received.

    The endpoint's message handler is a 'BarrierMessageHandler'.

    :ivar transactional_or_request_handler_advice_chain_or_poller:
    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    :ivar id:
    :ivar timeout: The time in milliseconds to suspend the thread. See
        `requires-reply`. Also, if the trigger message is received
        first, the time that thread will wait before logging an error
        and exiting.
    :ivar trigger_timeout: The time in milliseconds to suspend the
        trigger thread. If not provided a 'timeout' is used.
    :ivar requires_reply: Specify whether the barrier must return a
        non-null value. This value will be 'false' by default, but if
        set to 'true', a ReplyRequiredException will be thrown when the
        barrier times out.
    :ivar correlation_strategy: A reference to a bean that implements
        the decision algorithm as to whether a given message group is
        complete. The bean can be an implementation of the
        CorrelationStrategy interface or a POJO.
    :ivar correlation_strategy_method: A method defined on the bean
        referenced by correlation-strategy, that implements the
        correlation decision algorithm
    :ivar correlation_strategy_expression: A SpEL expression which
        implements correlation decision algorithm to apply to the
        Message (e.g., payload.getPerson().getId() - correlate based on
        the 'id' of the 'person' attribute of the message payload
        object)
    :ivar output_processor: A reference to a bean that implements
        'MessageGroupProcessor'. The processor is invoked to produce the
        result when the release is triggered. By default the payloads of
        the two messages are aggregated as a 'Collection' and the
        message headers are merged.
    :ivar discard_channel: The message channel to which to send a
        trigger message if it arrives after the main thread has timed
        out.
    """

    class Meta:
        name = "barrier"
        namespace = "http://www.springframework.org/schema/integration"

    transactional_or_request_handler_advice_chain_or_poller: list[
        TransactionalType | HandlerAdviceChainType | Poller
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "transactional",
                    "type": TransactionalType,
                    "max_occurs": 2,
                },
                {
                    "name": "request-handler-advice-chain",
                    "type": HandlerAdviceChainType,
                    "max_occurs": 2,
                },
                {
                    "name": "poller",
                    "type": Poller,
                    "max_occurs": 2,
                },
            ),
            "max_occurs": 2,
        },
    )
    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    timeout: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    trigger_timeout: str | None = field(
        default=None,
        metadata={
            "name": "trigger-timeout",
            "type": "Attribute",
        },
    )
    requires_reply: str | None = field(
        default=None,
        metadata={
            "name": "requires-reply",
            "type": "Attribute",
        },
    )
    correlation_strategy: str | None = field(
        default=None,
        metadata={
            "name": "correlation-strategy",
            "type": "Attribute",
        },
    )
    correlation_strategy_method: str | None = field(
        default=None,
        metadata={
            "name": "correlation-strategy-method",
            "type": "Attribute",
        },
    )
    correlation_strategy_expression: str | None = field(
        default=None,
        metadata={
            "name": "correlation-strategy-expression",
            "type": "Attribute",
        },
    )
    output_processor: str | None = field(
        default=None,
        metadata={
            "name": "output-processor",
            "type": "Attribute",
        },
    )
    discard_channel: str | None = field(
        default=None,
        metadata={
            "name": "discard-channel",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Bridge:
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.handler.BridgeHandler' that passes a
    Message to the output-channel without modifying it.

    :ivar other_element_or_poller:
    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    :ivar id:
    """

    class Meta:
        name = "bridge"
        namespace = "http://www.springframework.org/schema/integration"

    other_element_or_poller: list[Poller | object] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "poller",
                    "type": Poller,
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                },
            ),
        },
    )
    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ClaimCheckInType(CommonClaimCheckType):
    """
    :ivar poller:
    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "claimCheckInType"

    poller: Poller | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ClaimCheckOutType(CommonClaimCheckOutType):
    """
    :ivar poller:
    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "claimCheckOutType"

    poller: Poller | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CorrelatingMessageHandlerType(InnerEndpointDefinitionAware):
    """
    :ivar expire_transactional_or_expire_advice_chain:
    :ivar correlation_strategy: A reference to a bean that implements
        the decision algorithm as to whether a given message group is
        complete. The bean can be an implementation of the
        CorrelationStrategy interface or a POJO.
    :ivar correlation_strategy_method: A method defined on the bean
        referenced by correlation-strategy, that implements the
        correlation decision algorithm
    :ivar correlation_strategy_expression: A SpEL expression which
        implements correlation decision algorithm to apply to the
        Message (e.g., payload.getPerson().getId() - correlate based on
        the 'id' of the 'person' attribute of the message payload
        object)
    :ivar release_strategy: A reference to a bean that implements the
        release strategy. The bean can be an implementation of the
        ReleaseStrategy interface or a POJO
    :ivar release_strategy_method: A method defined on the bean
        referenced by release-strategy, that implements the completion
        decision algorithm.
    :ivar release_strategy_expression: A SpEL expression to evaluate
        against a root object that is the Collection of messages within
        the message group (e.g, size() > 6)
    :ivar group_timeout: A timeout in milliseconds to force the
        MessageGroup complete, when the 'ReleaseStrategy' does not
        'release' the group when the current Message arrives. If
        'group-timeout' is not provided or is less than '0' the
        MessageGroup won't be scheduled to be forced complete. The
        action taken when the group is forced complete depends on the
        'send-partial-result-on-expiry' attribute. Mutually exclusive
        with the 'group-timeout-expression' attribute.
    :ivar group_timeout_expression: A SpEL expression to evaluate a
        'group-timeout' with the MessageGroup as the #root evaluation
        context object for scheduling the MessageGroup forced
        completion, when the 'ReleaseStrategy' does not 'release' the
        group when the current Message arrives. If
        'group-timeout-expression' evaluates to 'null' or less than '0',
        the MessageGroup won't be scheduled to be forced complete. The
        action taken when the group is forced complete depends on the
        'send-partial-result-on-expiry' attribute. Can be evaluated
        directly to 'java.util.Date' instance for a scheduled task.
        Mutually exclusive with the 'group-timeout' attribute.
    :ivar scheduler: Provide a reference to the TaskScheduler instance
        to schedule 'forceComplete' on the MessageGroup when no new
        message is added to the MessageGroup within the 'group-timeout'
        or 'group-timeout-expression'. If it isn't provided, the default
        scheduler 'taskScheduler', registered in the ApplicationContext
        {ThreadPoolTaskScheduler} will be used. This attribute only
        applies if 'group-timeout' or 'group-timeout-expression' is
        specified.
    :ivar expire_groups_upon_timeout: Boolean flag specifying, if a
        group is completed due to timeout (reaper or
        'group-timeout(-expression)'), whether the group should be
        removed. When true, late arriving messages will form a new
        group. When false, they will be discarded. Default is 'true' for
        an aggregator and 'false' for a resequencer.
    :ivar pop_sequence: Boolean flag specifying, if the
        'MessageBuilder.popSequenceDetails()' should be called for the
        output message. Plays the opposite role to the
        'AbstractMessageSplitter.setApplySequence()'. Defaults to
        'true'.
    :ivar lock_registry: A reference to a
        'org.springframework.integration.support.locks.LockRegistry'
        bean to obtain 'java.util.concurrent.locks.Lock' by 'groupId'.
        Used for concurrent operations on MessageGroups. By default an
        internal 'DefaultLockRegistry' is used.
    :ivar discard_channel: The channel where the aggregator will send
        the messages that timed out (if send-partial-results- on-expiry
        is 'false').
    :ivar message_store: Reference to a MessageGroupStore for holding
        state in between message processing. The default is to use a
        volatile in-memory store, which means that unprocessed messages
        will be lost if the JVM exits. To customize the expiry of
        incomplete message groups configure the message store.
    :ivar send_partial_result_on_expiry: Specifies whether messages that
        expired should be aggregated and sent to the 'output-channel' or
        'replyChannel'. Messages are expired when their containing
        MessageGroup expires. One of the ways of expiring MessageGroups
        is by configuring a MessageGroupStoreReaper. However
        MessageGroups can alternatively be expired by simply calling
        MessageGroupStore.expireMessageGroups(timeout). That could be
        accomplished via a ControlBus operation or by simply invoking
        that method if you have a reference to the MessageGroupStore
        instance.
    :ivar empty_group_min_timeout: Empty groups exist after a group is
        released normally. This is to enable the detection and
        discarding of late-arriving messages. If you wish to run empty
        group deletion on a longer schedule than expiring partial
        groups, set this property. Empty groups will then not be removed
        from the MessageStore until they have not been modified for at
        least this number of milliseconds. If this is set, the group is
        scheduled for removal after normal or partial sequences group
        release. When a MessageGroupStoreReaper is configured to expire
        partial groups, empty groups are also removed, but using this
        value. Note that the actual time to expire an empty group will
        also be affected by the reaper's 'timeout' property and it could
        be as much as this value plus the timeout.
    :ivar release_lock_before_send: Set to true to release the message
        group lock before sending any output. See "Avoiding Deadlocks"
        in the Aggregator section of the reference manual for more
        information as to why this might be needed.
    :ivar expire_timeout: The timeout for old groups in the store to
        purge on startup. If 'expire-duration' is also provided, the
        purge task is scheduled periodically to purge old groups with
        this expiration timeout.
    :ivar expire_duration: The 'Duration' (in milliseconds) how often to
        run purge old groups scheduled task.
    :ivar group_condition_supplier: A reference to a
        'java.util.function.BiFunction' bean that may provide a group
        condition evaluated against the message to be added to the
        group.
    """

    class Meta:
        name = "correlating-message-handler-type"

    expire_transactional_or_expire_advice_chain: (
        TransactionalType | AdviceChainType | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "expire-transactional",
                    "type": TransactionalType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "expire-advice-chain",
                    "type": AdviceChainType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
            ),
        },
    )
    correlation_strategy: str | None = field(
        default=None,
        metadata={
            "name": "correlation-strategy",
            "type": "Attribute",
        },
    )
    correlation_strategy_method: str | None = field(
        default=None,
        metadata={
            "name": "correlation-strategy-method",
            "type": "Attribute",
        },
    )
    correlation_strategy_expression: str | None = field(
        default=None,
        metadata={
            "name": "correlation-strategy-expression",
            "type": "Attribute",
        },
    )
    release_strategy: str | None = field(
        default=None,
        metadata={
            "name": "release-strategy",
            "type": "Attribute",
        },
    )
    release_strategy_method: str | None = field(
        default=None,
        metadata={
            "name": "release-strategy-method",
            "type": "Attribute",
        },
    )
    release_strategy_expression: str | None = field(
        default=None,
        metadata={
            "name": "release-strategy-expression",
            "type": "Attribute",
        },
    )
    group_timeout: str | None = field(
        default=None,
        metadata={
            "name": "group-timeout",
            "type": "Attribute",
        },
    )
    group_timeout_expression: str | None = field(
        default=None,
        metadata={
            "name": "group-timeout-expression",
            "type": "Attribute",
        },
    )
    scheduler: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    expire_groups_upon_timeout: bool | str | None = field(
        default=None,
        metadata={
            "name": "expire-groups-upon-timeout",
            "type": "Attribute",
        },
    )
    pop_sequence: bool | str = field(
        default=True,
        metadata={
            "name": "pop-sequence",
            "type": "Attribute",
        },
    )
    lock_registry: str | None = field(
        default=None,
        metadata={
            "name": "lock-registry",
            "type": "Attribute",
        },
    )
    discard_channel: str | None = field(
        default=None,
        metadata={
            "name": "discard-channel",
            "type": "Attribute",
        },
    )
    message_store: str | None = field(
        default=None,
        metadata={
            "name": "message-store",
            "type": "Attribute",
        },
    )
    send_partial_result_on_expiry: str | None = field(
        default=None,
        metadata={
            "name": "send-partial-result-on-expiry",
            "type": "Attribute",
        },
    )
    empty_group_min_timeout: str | None = field(
        default=None,
        metadata={
            "name": "empty-group-min-timeout",
            "type": "Attribute",
        },
    )
    release_lock_before_send: bool | str | None = field(
        default=None,
        metadata={
            "name": "release-lock-before-send",
            "type": "Attribute",
        },
    )
    expire_timeout: str | None = field(
        default=None,
        metadata={
            "name": "expire-timeout",
            "type": "Attribute",
        },
    )
    expire_duration: str | None = field(
        default=None,
        metadata={
            "name": "expire-duration",
            "type": "Attribute",
        },
    )
    group_condition_supplier: str | None = field(
        default=None,
        metadata={
            "name": "group-condition-supplier",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Enricher(EnricherType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.transformer.ContentEnricher' that
    passes a Message to its request-channel and then expects a reply
    Message.

    The reply Message then becomes the root object for evaluation of
    expressions to enrich the target payload.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "enricher"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ExceptionTypeRouterType(CommonExceptionTypeRouterType):
    """
    :ivar poller:
    :ivar mapping: Element defines the rules for this router to map the
        exception type of the payload to the corresponding channel.
        (e.g. <int:mapping
        exception-type='java.lang.NullPointerException'
        channel='npeChannel'/>)

        The most specific matching exception type is determined by
        navigating the hierarchy of 'exception causes' (e.g.,
        payload.getCause()).
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "exceptionTypeRouterType"

    poller: Poller | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    mapping: list[MappingExceptionTypeChannelType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
            "min_occurs": 1,
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class FilterType(ExpressionOrInnerEndpointDefinitionAwareNoAdviceChain):
    """
    :ivar transactional:
    :ivar request_handler_advice_chain:
    :ivar discard_channel: The channel where the filter will send the
        messages that were dropped
    :ivar throw_exception_on_rejection: Throw an exception if the filter
        rejects the message (default false).
    """

    class Meta:
        name = "filter-type"

    transactional: TransactionalType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    request_handler_advice_chain: (
        FilterType.RequestHandlerAdviceChain | None
    ) = field(
        default=None,
        metadata={
            "name": "request-handler-advice-chain",
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    discard_channel: str | None = field(
        default=None,
        metadata={
            "name": "discard-channel",
            "type": "Attribute",
        },
    )
    throw_exception_on_rejection: bool | str = field(
        default=False,
        metadata={
            "name": "throw-exception-on-rejection",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class RequestHandlerAdviceChain(HandlerAdviceChainType):
        """
        :ivar discard_within_advice: When true (default) any discard
            action (and exception thrown) will occur within the scope of
            the advice class(es) in the chain. Otherwise, these actions
            will occur after the advice chain returns.
        """

        discard_within_advice: str = field(
            default="true",
            metadata={
                "name": "discard-within-advice",
                "type": "Attribute",
            },
        )


@dataclass(kw_only=True)
class HeaderEnricher(HeaderEnricherType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.transformer.HeaderEnricher' for values
    defined in the MessageHeaders.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "header-enricher"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class HeaderValueRouterType(CommonHeaderValueRouterType):
    """
    :ivar poller:
    :ivar mapping: Defines mapping rules for this router (e.g., mapping
        value='foo' channel='myChannel')
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "headerValueRouterType"

    poller: Poller | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    mapping: list[MappingValueChannelType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class JsonToObjectTransformerType:
    """
    :ivar poller:
    :ivar type_value: Fully qualified name of the java type to be
        created by this transformer (e.g. foo.bar.Foo)
    :ivar object_mapper: Optional reference to a JsonObjectMapper
        instance. By default, a JsonObjectMapper that uses a Jackson 2
        ObjectMapper.
    :ivar id:
    :ivar value_type_expression: The SpEL expression to build a
        'ResolvableType' for the payload to convert from incoming JSON.
        By default this transformer consults 'JsonHeaders' in the
        request message. If this expression returns null or throws
        'ClassNotFoundException', the transformer falls back to the
        configured 'type'.
    """

    class Meta:
        name = "json-to-object-transformer-type"

    poller: list[Poller] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    object_mapper: object | None = field(
        default=None,
        metadata={
            "name": "object-mapper",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value_type_expression: str | None = field(
        default=None,
        metadata={
            "name": "value-type-expression",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class LoggingChannelAdapter(OutboundChannelAdapterType):
    """
    Defines a Message Producing Endpoint for the
    'org.springframework.integration.handler.LoggingHandler'.

    :ivar level: Specify the log level.
    :ivar logger_name: Provide a name for the logger. This is useful
        when there are multiple logging Channel Adapters configured, and
        you would like to differentiate them within the actual log. By
        default the logger name will be the fully qualified class name
        of the LoggingHandler implementation.
    :ivar expression: Provide a SpEL expression to be evaluated against
        the Message as the root object. For example, the default
        behavior is equivalent to an expression of "payload", or an
        expression may evaluate against the payload itself
        ("payload.address.city") or headers ("headers.foo"). This
        attribute and the 'log-full-message' attribute are mutually
        exclusive. See the documentation on the 'log-full-message'
        attribute for more information.
    :ivar log_full_message: Specify whether to log the full message.
        This attribute and the 'expression' attribute are mutually
        exclusive. Setting this to true is equivalent to setting an
        expression value of "#root" since the Message is the root object
        against which the expression will be evaluated. If no
        'expression' is provided, and this value is false (the default),
        only the payload will be logged.
    """

    class Meta:
        name = "logging-channel-adapter"
        namespace = "http://www.springframework.org/schema/integration"

    level: LoggingLevel | str = field(
        default=LoggingLevel.INFO,
        metadata={
            "type": "Attribute",
        },
    )
    logger_name: str | None = field(
        default=None,
        metadata={
            "name": "logger-name",
            "type": "Attribute",
        },
    )
    expression: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    log_full_message: object | None = field(
        default=None,
        metadata={
            "name": "log-full-message",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class MapToObjectTransformerType:
    """
    :ivar poller:
    :ivar type_value: Fully qualified name of the java type to be
        created by this transformer (e.g. foo.bar.Foo) NOTE: This
        attribute is mutually-exclusive with 'ref'.
    :ivar ref: The name of the bean to be produced by this transformer.
        The bean MUST BE of scope 'prototype'. NOTE: This attribute is
        mutually-exclusive with 'type'.
    :ivar id:
    """

    class Meta:
        name = "map-to-object-transformer-type"

    poller: list[Poller] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    ref: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class MethodInvokingChannelAdapterType(OutboundChannelAdapterType):
    """
    :ivar ref: A reference to a bean defined in the application context.
    :ivar method: A method defined on the bean referenced by 'ref'
        attribute
    :ivar expression: SpEL expression to be evaluated for each triggered
        execution. The result of the evaluation will be passed as the
        payload of the Message that is sent to the MessageChannel.
    """

    class Meta:
        name = "methodInvokingChannelAdapterType"

    ref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    method: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    expression: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ObjectToJsonTransformerType:
    """
    :ivar poller:
    :ivar content_type: Allows you to set the 'content-type' Message
        header. When a 'content-type' header is already present on the
        input message, the transformer will only override that value IF
        this attribute is explicitly set (e.g.,
        content-type="text/x-json"). If this attribute is omitted, the
        transformer will set the 'content-type' header to
        "application/json", when there is no existing 'content-type'
        header on the input message. Setting the attribute to an empty
        string ("") will suppress setting the header to the default
        value, but will not remove the header, if present on the input
        message. If you wish to remove an existing header, use a
        <header-filter/> before or after the transformer.
    :ivar object_mapper: Optional reference to a JsonObjectMapper
        instance. By default, a JsonObjectMapper that uses a Jackson 2
        ObjectMapper.
    :ivar result_type: The type of the JSON transformation result.
        'STRING' and 'NODE' values are allowed. If 'NODE', the JSON
        result tree depends on the provided implementation of
        'org.springframework.integration.support.json.JsonObjectMapper'
        (e.g. JsonNode for Jackson). The default value is 'STRING'.
    :ivar id:
    """

    class Meta:
        name = "object-to-json-transformer-type"

    poller: list[Poller] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    content_type: object | None = field(
        default=None,
        metadata={
            "name": "content-type",
            "type": "Attribute",
        },
    )
    object_mapper: object | None = field(
        default=None,
        metadata={
            "name": "object-mapper",
            "type": "Attribute",
        },
    )
    result_type: JsonResultTypeEnumeration | str = field(
        default=JsonResultTypeEnumeration.STRING,
        metadata={
            "name": "result-type",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class PayloadDeserializingTransformerType:
    """
    :ivar poller:
    :ivar deserializer: Reference to a Deserializer instance to convert
        from a byte array to an object. This is optional. The default
        will use standard Java deserialization.
    :ivar allow_list: When using the default Deserializer, a list of
        package/class patterns indicating classes that are allowed to be
        deserialized. Consider providing this if you receive data from
        untrusted sources. Example: "com.mycom.*, com.yourcom.*".
    :ivar id:
    """

    class Meta:
        name = "payload-deserializing-transformer-type"

    poller: list[Poller] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    deserializer: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    allow_list: object | None = field(
        default=None,
        metadata={
            "name": "allow-list",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class PayloadSerializingTransformerType:
    """
    :ivar poller:
    :ivar serializer: Reference to a Serializer instance to convert from
        an object to a byte array. This is optional. The default will
        use standard Java serialization.
    :ivar id:
    """

    class Meta:
        name = "payload-serializing-transformer-type"

    poller: list[Poller] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    serializer: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class PayloadTypeRouterType(CommonPayloadTypeRouterType):
    """
    :ivar poller:
    :ivar mapping: Element defines the rules for this router to map the
        type of a payload to the corresponding channel (e.g.
        <int:mapping value='java.lang.String'
        channel='stringChannel'/>).
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "payloadTypeRouterType"

    poller: Poller | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    mapping: list[MappingTypeChannelType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
            "min_occurs": 1,
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class RecipientListRouterType(AbstractRouterType):
    """
    :ivar poller:
    :ivar recipient: An expression to be evaluated to determine if this
        recipient should be included in the recipient list for a given
        input Message. The evaluation result of the expression must be a
        boolean. If this attribute is not defined, the channel will
        always be among the list of recipients.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "recipientListRouterType"

    poller: Poller | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    recipient: list[RecipientSelectorExpressionChannelType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class RouterType(CommonRouterType):
    """
    :ivar poller:
    :ivar expression: You can use SpEL Expressions to implement simple
        computations. Generally a SpEL expression is evaluated and the
        result is either a channel name or alternatively the result can
        be mapped to a channel using the 'mapping' sub-element.

        The SpEL expression can return a Collection, effectively making
        this Router a Dynamic Recipient List Router. Whenever the
        expression returns multiple channel values the Message will be
        forwarded to each channel.
    :ivar mapping: Defines mapping rules for this router (e.g., mapping
        value='foo' channel='myChannel')
    :ivar other_element:
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "routerType"

    poller: Poller | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    expression: InnerExpressionType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    mapping: list[MappingValueChannelType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    other_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ServiceActivatorType(ExpressionOrInnerEndpointDefinitionAware):
    """
    :ivar async_value: If the service method returns a
        ListenableFuture<?> and this flag is 'true', the calling thread
        is released immediately. The remaining flow will run on the
        thread that completes the future. If 'false' (default), the
        future will be sent as the payload of the result message. This
        has no effect with any other type of return.
    :ivar not_propagated_headers: Header patterns ("xxx*", "*xxx",
        "*xxx*" or "xxx*yyy") that will NOT be copied from the inbound
        message. '*' means do not copy headers at all.
    """

    class Meta:
        name = "serviceActivatorType"

    async_value: object | None = field(
        default=None,
        metadata={
            "name": "async",
            "type": "Attribute",
        },
    )
    not_propagated_headers: object | None = field(
        default=None,
        metadata={
            "name": "not-propagated-headers",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class SpecializedTransformerType:
    class Meta:
        name = "specialized-transformer-type"

    poller: Poller | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.springframework.org/schema/integration",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class SplitterType(ExpressionOrInnerEndpointDefinitionAware):
    """
    :ivar apply_sequence: Set this flag to false to prevent adding
        sequence related headers in this splitter. This can be
        convenient in cases where the set sequence numbers conflict with
        downstream custom aggregations. When true, existing correlation
        and sequence related headers are pushed onto a stack; downstream
        components, such as aggregators may pop the stack to revert the
        existing headers after aggregation. Default is 'true'.
    :ivar delimiters: Provide one or more delimiters (as a single String
        value, e.g. delimiters=",;:") for tokenizing String-typed
        payload values. This attribute is only allowed if no 'ref' or
        'expression' have been provided since that is when the
        DefaultMessageSplitter would be used, and it's the
        implementation that contains the "delimiters" property.
    :ivar discard_channel: The channel where the splitter will send the
        messages that return an empty container from split function.
    """

    class Meta:
        name = "splitter-type"

    apply_sequence: str | None = field(
        default=None,
        metadata={
            "name": "apply-sequence",
            "type": "Attribute",
        },
    )
    delimiters: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    discard_channel: str | None = field(
        default=None,
        metadata={
            "name": "discard-channel",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Transformer(ExpressionOrInnerEndpointDefinitionAware):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.transformer.MessageTransformingHandler'
    based on the 'org.springframework.integration.transformer.Transformer'
    strategy.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "transformer"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class AggregatorType(CorrelatingMessageHandlerType):
    """
    :ivar expression: A SpEL expression to be evaluated against the
        input message list as its root object.
    :ivar expire_groups_upon_completion: Boolean flag specifying if
        MessageGroup should be removed once completed. Useful for
        handling late arrival use cases where messages arriving with the
        correlationKey that is the same as the completed MessageGroup
        will be discarded. Default is 'false'
    :ivar headers_function: A reference to the 'Function' for merging
        and computing message headers for reply based on the
        'MessageGroup' to release.
    """

    class Meta:
        name = "aggregator-type"

    expression: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    expire_groups_upon_completion: bool | str = field(
        default=False,
        metadata={
            "name": "expire-groups-upon-completion",
            "type": "Attribute",
        },
    )
    headers_function: str | None = field(
        default=None,
        metadata={
            "name": "headers-function",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ClaimCheckIn(ClaimCheckInType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.transformer.ClaimCheckInTransformer'
    that stores a Message and returns a new Message, whose payload is the
    id of the stored Message.
    """

    class Meta:
        name = "claim-check-in"
        namespace = "http://www.springframework.org/schema/integration"


@dataclass(kw_only=True)
class ClaimCheckOut(ClaimCheckOutType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.transformer.ClaimCheckOutTransformer'
    that accepts a Message whose payload is a UUID and retrieves the
    Message associated with that id from a MessageStore if available (else
    null).
    """

    class Meta:
        name = "claim-check-out"
        namespace = "http://www.springframework.org/schema/integration"


@dataclass(kw_only=True)
class ExceptionTypeRouter(ExceptionTypeRouterType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.router.ErrorMessageExceptionTypeRouter'
    which resolves the target MessageChannel for messages whose payload is
    an Exception.

    The channel resolution is based upon the most specific cause of the
    error for which a channel mapping exists.
    """

    class Meta:
        name = "exception-type-router"
        namespace = "http://www.springframework.org/schema/integration"


@dataclass(kw_only=True)
class Filter(FilterType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.filter.MessageFilter' that is used to
    decide whether a Message should be passed along or dropped based on
    some criteria.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "filter"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class HeaderValueRouter(HeaderValueRouterType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.router.HeaderValueRouter'.

    The 'header-name' attribute specifies which header value to lookup.
    That header value can then provide the name of a channel to be
    resolved. Alternatively, 1 or more 'mapping' sub-elements may be
    provided with expected header values mapped to channels.
    """

    class Meta:
        name = "header-value-router"
        namespace = "http://www.springframework.org/schema/integration"


@dataclass(kw_only=True)
class JsonToObjectTransformer(JsonToObjectTransformerType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.json.JsonToObjectTransformer' that
    converts a JSON String to an object.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "json-to-object-transformer"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class MapToObjectTransformer(MapToObjectTransformerType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.transformer.MapToObjectTransformer'
    that converts SpEL-based Map to an object.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "map-to-object-transformer"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ObjectToJsonTransformer(ObjectToJsonTransformerType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.json.ObjectToJsonTransformer' that
    converts any Object payload to a JSON String.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "object-to-json-transformer"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ObjectToMapTransformerType(SpecializedTransformerType):
    """
    :ivar flatten: Specifies if the result Map of Maps should be
        transformed further to flat keys of object's property paths.
        Default is 'true'.
    :ivar object_mapper: Optional reference to a JsonObjectMapper
        instance. By default, a JsonObjectMapper that uses a
        JsonObjectMapperProvider.
    """

    class Meta:
        name = "object-to-map-transformer-type"

    flatten: str = field(
        default="true",
        metadata={
            "type": "Attribute",
        },
    )
    object_mapper: object | None = field(
        default=None,
        metadata={
            "name": "object-mapper",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class OutboundChannelAdapter(MethodInvokingChannelAdapterType):
    """
    Defines an endpoint for the
    'org.springframework.integration.handler.ExpressionEvaluatingMessageHandler'
    or
    'org.springframework.integration.handler.MethodInvokingMessageHandler'.
    """

    class Meta:
        name = "outbound-channel-adapter"
        namespace = "http://www.springframework.org/schema/integration"


@dataclass(kw_only=True)
class PayloadDeserializingTransformer(PayloadDeserializingTransformerType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.transformer.PayloadDeserializingTransformer'
    that converts a byte array to an object.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "payload-deserializing-transformer"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class PayloadSerializingTransformer(PayloadSerializingTransformerType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.transformer.PayloadSerializingTransformer'
    that converts an object payload to a byte array.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "payload-serializing-transformer"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class PayloadTypeRouter(PayloadTypeRouterType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.router.PayloadTypeRouter'.

    The 'mapping' sub-elements specify the associations between Java types
    and target channels.
    """

    class Meta:
        name = "payload-type-router"
        namespace = "http://www.springframework.org/schema/integration"


@dataclass(kw_only=True)
class RecipientListRouter(RecipientListRouterType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.router.RecipientListRouter'.

    A RecipientListRouter will send each received Message to a statically
    defined list of Message Channels.

    Another convenient option when configuring a RecipientListRouter is to
    define the 'selector-expression' for the 'mapping' sub elements. The
    'selector-expression' uses Spring Expression Language (SpEL) and can be
    used as selectors for individual recipient channels.

    This is similar to using a Filter at the beginning of 'chain' to act as
    a "Selective Consumer". However, in this case, it's all combined rather
    concisely into the router's configuration.
    """

    class Meta:
        name = "recipient-list-router"
        namespace = "http://www.springframework.org/schema/integration"


@dataclass(kw_only=True)
class ResequencerType(CorrelatingMessageHandlerType):
    """
    :ivar release_partial_sequences: Flag to say that partial sequences
        can be released (e.g. 1-4 of 10). Defaults to true, so the
        sequence has to be complete before any messages are released.
        This is mutually exclusive with the release-strategy attribute
        (either or none can be specified , but not both).
    """

    class Meta:
        name = "resequencer-type"

    release_partial_sequences: str | None = field(
        default=None,
        metadata={
            "name": "release-partial-sequences",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Router(RouterType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.router.AbstractMessageProcessingRouter'
    implementation that serves as an adapter for invoking a method on any
    Spring-managed object as specified by the "ref" and "method"
    attributes.
    """

    class Meta:
        name = "router"
        namespace = "http://www.springframework.org/schema/integration"


@dataclass(kw_only=True)
class ServiceActivator(ServiceActivatorType):
    """
    Defines an endpoint for the
    'org.springframework.integration.handler.ServiceActivatingHandler' for
    exposing any bean reference as a service that receives request Messages
    from an 'input-channel' and may send reply Messages to an
    'output-channel'.

    The 'ref' may point to an instance that has either a single public
    method or a method with the @ServiceActivator annotation. Otherwise,
    the 'method' attribute should be provided along with 'ref'.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "service-activator"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class SpecializedTransformerCharsetAwareType(SpecializedTransformerType):
    """
    :ivar charset: Allows you to specify the Charset (e.g., US-ASCII,
        ISO-8859-1, UTF-8) to be used when transforming byte[]. [UTF-8]
        is the default
    """

    class Meta:
        name = "specialized-transformer-charset-aware-type"

    charset: str = field(
        default="UTF-8",
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Splitter(SplitterType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.splitter.AbstractMessageProcessingSplitter'
    implementation or
    'org.springframework.integration.splitter.DefaultMessageSplitter'.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "splitter"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class StreamTransformerType(SpecializedTransformerType):
    """
    :ivar charset: Allows you to specify the Charset (e.g., US-ASCII,
        ISO-8859-1, UTF-8) to be used when transforming byte[]. None by
        default, meaning the payload will be byte[].
    """

    class Meta:
        name = "stream-transformer-type"

    charset: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class SyslogToMapTransformer(SpecializedTransformerType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.transformer.SyslogToMapTransformer'
    that converts an RFC5424 packet to a Map.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "syslog-to-map-transformer"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Aggregator(AggregatorType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.config.AggregatorFactoryBean'.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "aggregator"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ObjectToMapTransformer(ObjectToMapTransformerType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.transformer.ObjectToMapTransformer'
    that converts any Object payload to a SpEL Map.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "object-to-map-transformer"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ObjectToStringTransformer(SpecializedTransformerCharsetAwareType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.transformer.ObjectToStringTransformer'
    that converts any Object payload to a String by invoking its toString()
    method.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "object-to-string-transformer"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Resequencer(ResequencerType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.aggregator.ResequencingMessageHandler'.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "resequencer"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ScatterGatherType:
    """
    Base type for 'scatter-gather' elements.

    :ivar scatterer_or_gatherer:
    :ivar id: 'id' value:

        - Identifies the underlying Spring bean definition
          (AbstractEndpoint)
        - as MessageHandler bean alias together with suffix '.handler'
        - as a RecipientListRouter bean together with suffix
          '.scatterer'
        - as a AggregatingMessageHandler bean together with suffix
          '.gatherer'
    :ivar scatter_channel: Identifies the channel to send a message for
        'auction' Scatter-Gather pattern variant. Mutually exclusive
        with 'scatterer' sub-element.
    :ivar gather_channel: Identifies the channel to receive reply
        Messages for gathering.
    :ivar gather_timeout: Allows to specify how long the Scatter-Gather
        will wait for reply Messages for gathering. Value is specified
        in milliseconds.
    :ivar requires_reply: Specify whether the Scatter-Gather must return
        a non-null value. This value is 'true' by default, hence a
        ReplyRequiredException will be thrown when the underlying
        aggregator returns a null value after 'gather-timeout'. Note, if
        'null' is a possibility, the 'gather-timeout' should not be
        specified as negative to avoid an indefinite wait.
    """

    class Meta:
        name = "scatter-gather-type"

    scatterer_or_gatherer: list[
        ScatterGatherType.Scatterer | AggregatorType
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "scatterer",
                    "type": ForwardRef("ScatterGatherType.Scatterer"),
                    "namespace": "http://www.springframework.org/schema/integration",
                    "max_occurs": 2,
                },
                {
                    "name": "gatherer",
                    "type": AggregatorType,
                    "namespace": "http://www.springframework.org/schema/integration",
                    "max_occurs": 2,
                },
            ),
            "max_occurs": 2,
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    scatter_channel: str | None = field(
        default=None,
        metadata={
            "name": "scatter-channel",
            "type": "Attribute",
        },
    )
    gather_channel: str | None = field(
        default=None,
        metadata={
            "name": "gather-channel",
            "type": "Attribute",
        },
    )
    gather_timeout: str = field(
        default="30000",
        metadata={
            "name": "gather-timeout",
            "type": "Attribute",
        },
    )
    requires_reply: str = field(
        default="true",
        metadata={
            "name": "requires-reply",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class Scatterer(AbstractRouterType):
        """
        :ivar recipient: An expression to be evaluated to determine if
            this recipient should be included in the recipient list for
            a given input Message. The evaluation result of the
            expression must be a boolean. If this attribute is not
            defined, the channel will always be among the list of
            recipients.
        """

        recipient: list[RecipientSelectorExpressionChannelType] = field(
            default_factory=list,
            metadata={
                "type": "Element",
                "namespace": "http://www.springframework.org/schema/integration",
            },
        )


@dataclass(kw_only=True)
class StreamTransformer(StreamTransformerType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.transformer.StreamTransformer' that
    converts an 'InputStream' payload to a byte[] or String.

    Providing a 'charset' signals that the conversion to String is
    required.

    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "stream-transformer"
        namespace = "http://www.springframework.org/schema/integration"

    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ChainElementsGroupChain:
    class Meta:
        global_type = False

    choice: list[
        ServiceActivatorType
        | SplitterType
        | ExpressionOrInnerEndpointDefinitionAware
        | HeaderEnricherType
        | HeaderFilterType
        | EnricherType
        | FilterType
        | AggregatorType
        | ResequencerType
        | RouterTypeChain
        | PayloadTypeRouterTypeChain
        | ChainElementsGroupRecipientListRouter
        | ExceptionTypeRouterTypeChain
        | HeaderValueRouterTypeChain
        | DelayerType
        | InnerGatewayType
        | PayloadSerializingTransformerType
        | PayloadDeserializingTransformerType
        | SpecializedTransformerCharsetAwareType
        | ObjectToMapTransformerType
        | MapToObjectTransformerType
        | ObjectToJsonTransformerType
        | JsonToObjectTransformerType
        | StreamTransformerType
        | SpecializedTransformerType
        | ClaimCheckInTypeChain
        | ClaimCheckOutTypeChain
        | ControlBusType
        | ScatterGatherType
        | ChainElementsGroupChain
        | object
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "service-activator",
                    "type": ServiceActivatorType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "splitter",
                    "type": SplitterType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "transformer",
                    "type": ExpressionOrInnerEndpointDefinitionAware,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "header-enricher",
                    "type": HeaderEnricherType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "header-filter",
                    "type": HeaderFilterType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "enricher",
                    "type": EnricherType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "filter",
                    "type": FilterType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "aggregator",
                    "type": AggregatorType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "resequencer",
                    "type": ResequencerType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "router",
                    "type": RouterTypeChain,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "payload-type-router",
                    "type": PayloadTypeRouterTypeChain,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "recipient-list-router",
                    "type": ChainElementsGroupRecipientListRouter,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "exception-type-router",
                    "type": ExceptionTypeRouterTypeChain,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "header-value-router",
                    "type": HeaderValueRouterTypeChain,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "delayer",
                    "type": DelayerType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "gateway",
                    "type": InnerGatewayType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "payload-serializing-transformer",
                    "type": PayloadSerializingTransformerType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "payload-deserializing-transformer",
                    "type": PayloadDeserializingTransformerType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "object-to-string-transformer",
                    "type": SpecializedTransformerCharsetAwareType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "object-to-map-transformer",
                    "type": ObjectToMapTransformerType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "map-to-object-transformer",
                    "type": MapToObjectTransformerType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "object-to-json-transformer",
                    "type": ObjectToJsonTransformerType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "json-to-object-transformer",
                    "type": JsonToObjectTransformerType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "stream-transformer",
                    "type": StreamTransformerType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "syslog-to-map-transformer",
                    "type": SpecializedTransformerType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "claim-check-in",
                    "type": ClaimCheckInTypeChain,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "claim-check-out",
                    "type": ClaimCheckOutTypeChain,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "control-bus",
                    "type": ControlBusType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "scatter-gather",
                    "type": ScatterGatherType,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "chain",
                    "type": ForwardRef("ChainElementsGroupChain"),
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                },
            ),
        },
    )
    outbound_channel_adapter_or_logging_channel_adapter: (
        MethodInvokingChannelAdapterTypeChain
        | LoggingChannelAdapterTypeChain
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "outbound-channel-adapter",
                    "type": MethodInvokingChannelAdapterTypeChain,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
                {
                    "name": "logging-channel-adapter",
                    "type": LoggingChannelAdapterTypeChain,
                    "namespace": "http://www.springframework.org/schema/integration",
                },
            ),
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ScatterGather(ScatterGatherType):
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.scattergather.ScatterGatherHandler'.

    :ivar poller:
    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    """

    class Meta:
        name = "scatter-gather"
        namespace = "http://www.springframework.org/schema/integration"

    poller: Poller | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Chain:
    """
    Defines a Consumer Endpoint for the
    'org.springframework.integration.handler.MessageHandlerChain' composed
    of a chain of Message Handlers.

    :ivar choice:
    :ivar output_channel: Identifies the Message channel where Message
        will be sent after it's being processed by this endpoint
    :ivar send_timeout: Specify the maximum amount of time in
        milliseconds to wait when sending a reply Message to the output
        channel. It is applied only if the output channel has some
        'sending' limitations, e.g. QueueChannel with fixed a
        'capacity'. In this case a MessageDeliveryException is thrown.
        The 'send-timeout' is ignored in case of
        AbstractSubscribableChannel implementations. Defaults to 30
        seconds to not block the process indefinitely.
    :ivar input_channel: The receiving Message channel of this endpoint
    :ivar order: Specifies the order for invocation when this endpoint
        is connected as a subscriber to a channel. This is particularly
        relevant when that channel is using a "failover" dispatching
        strategy. It has no effect when this endpoint itself is a
        Polling Consumer for a channel with a queue.
    :ivar auto_startup: Boolean value indicating whether this endpoint
        should start automatically.
    :ivar phase: The lifecycle phase within which this endpoint should
        start and stop. The lower the value the earlier this endpoint
        will start and the later it will stop. The default is 0. Values
        can be negative. See SmartLifeCycle.
    :ivar role: Assigns this endpoint to a role. Endpoints in a role can
        be started/stopped as a group. See
        'SmartLifecycleRoleController'.
    :ivar id:
    """

    class Meta:
        name = "chain"
        namespace = "http://www.springframework.org/schema/integration"

    choice: list[
        BasePollerType
        | ServiceActivatorType
        | SplitterType
        | ExpressionOrInnerEndpointDefinitionAware
        | HeaderEnricherType
        | HeaderFilterType
        | EnricherType
        | FilterType
        | AggregatorType
        | ResequencerType
        | RouterTypeChain
        | PayloadTypeRouterTypeChain
        | ChainElementsGroupRecipientListRouter
        | ExceptionTypeRouterTypeChain
        | HeaderValueRouterTypeChain
        | DelayerType
        | InnerGatewayType
        | PayloadSerializingTransformerType
        | PayloadDeserializingTransformerType
        | SpecializedTransformerCharsetAwareType
        | ObjectToMapTransformerType
        | MapToObjectTransformerType
        | ObjectToJsonTransformerType
        | JsonToObjectTransformerType
        | StreamTransformerType
        | SpecializedTransformerType
        | ClaimCheckInTypeChain
        | ClaimCheckOutTypeChain
        | ControlBusType
        | ScatterGatherType
        | ChainElementsGroupChain
        | MethodInvokingChannelAdapterTypeChain
        | LoggingChannelAdapterTypeChain
        | object
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "poller",
                    "type": BasePollerType,
                },
                {
                    "name": "service-activator",
                    "type": ServiceActivatorType,
                },
                {
                    "name": "splitter",
                    "type": SplitterType,
                },
                {
                    "name": "transformer",
                    "type": ExpressionOrInnerEndpointDefinitionAware,
                },
                {
                    "name": "header-enricher",
                    "type": HeaderEnricherType,
                },
                {
                    "name": "header-filter",
                    "type": HeaderFilterType,
                },
                {
                    "name": "enricher",
                    "type": EnricherType,
                },
                {
                    "name": "filter",
                    "type": FilterType,
                },
                {
                    "name": "aggregator",
                    "type": AggregatorType,
                },
                {
                    "name": "resequencer",
                    "type": ResequencerType,
                },
                {
                    "name": "router",
                    "type": RouterTypeChain,
                },
                {
                    "name": "payload-type-router",
                    "type": PayloadTypeRouterTypeChain,
                },
                {
                    "name": "recipient-list-router",
                    "type": ChainElementsGroupRecipientListRouter,
                },
                {
                    "name": "exception-type-router",
                    "type": ExceptionTypeRouterTypeChain,
                },
                {
                    "name": "header-value-router",
                    "type": HeaderValueRouterTypeChain,
                },
                {
                    "name": "delayer",
                    "type": DelayerType,
                },
                {
                    "name": "gateway",
                    "type": InnerGatewayType,
                },
                {
                    "name": "payload-serializing-transformer",
                    "type": PayloadSerializingTransformerType,
                },
                {
                    "name": "payload-deserializing-transformer",
                    "type": PayloadDeserializingTransformerType,
                },
                {
                    "name": "object-to-string-transformer",
                    "type": SpecializedTransformerCharsetAwareType,
                },
                {
                    "name": "object-to-map-transformer",
                    "type": ObjectToMapTransformerType,
                },
                {
                    "name": "map-to-object-transformer",
                    "type": MapToObjectTransformerType,
                },
                {
                    "name": "object-to-json-transformer",
                    "type": ObjectToJsonTransformerType,
                },
                {
                    "name": "json-to-object-transformer",
                    "type": JsonToObjectTransformerType,
                },
                {
                    "name": "stream-transformer",
                    "type": StreamTransformerType,
                },
                {
                    "name": "syslog-to-map-transformer",
                    "type": SpecializedTransformerType,
                },
                {
                    "name": "claim-check-in",
                    "type": ClaimCheckInTypeChain,
                },
                {
                    "name": "claim-check-out",
                    "type": ClaimCheckOutTypeChain,
                },
                {
                    "name": "control-bus",
                    "type": ControlBusType,
                },
                {
                    "name": "scatter-gather",
                    "type": ScatterGatherType,
                },
                {
                    "name": "chain",
                    "type": ChainElementsGroupChain,
                },
                {
                    "name": "outbound-channel-adapter",
                    "type": MethodInvokingChannelAdapterTypeChain,
                },
                {
                    "name": "logging-channel-adapter",
                    "type": LoggingChannelAdapterTypeChain,
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##other",
                },
            ),
        },
    )
    output_channel: str | None = field(
        default=None,
        metadata={
            "name": "output-channel",
            "type": "Attribute",
        },
    )
    send_timeout: str | None = field(
        default=None,
        metadata={
            "name": "send-timeout",
            "type": "Attribute",
        },
    )
    input_channel: str | None = field(
        default=None,
        metadata={
            "name": "input-channel",
            "type": "Attribute",
        },
    )
    order: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    auto_startup: bool | str | None = field(
        default=None,
        metadata={
            "name": "auto-startup",
            "type": "Attribute",
        },
    )
    phase: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
