from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.integration import AggregatorType
from spring.models.org.springframework.schema.integration import BasePollerType
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import ChainElementsGroupChain
from spring.models.org.springframework.schema.integration import ChainElementsGroupRecipientListRouter
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ClaimCheckInTypeChain
from spring.models.org.springframework.schema.integration import ClaimCheckOutTypeChain
from spring.models.org.springframework.schema.integration import ControlBusType
from spring.models.org.springframework.schema.integration import EnricherType
from spring.models.org.springframework.schema.integration import ExceptionTypeRouterTypeChain
from spring.models.org.springframework.schema.integration import ExpressionOrInnerEndpointDefinitionAware
from spring.models.org.springframework.schema.integration import FilterType
from spring.models.org.springframework.schema.integration import HeaderEnricherType
from spring.models.org.springframework.schema.integration import HeaderFilterType
from spring.models.org.springframework.schema.integration import HeaderValueRouterTypeChain
from spring.models.org.springframework.schema.integration import InnerGatewayType
from spring.models.org.springframework.schema.integration import JsonToObjectTransformerType
from spring.models.org.springframework.schema.integration import LoggingChannelAdapterTypeChain
from spring.models.org.springframework.schema.integration import LoggingLevel
from spring.models.org.springframework.schema.integration import MapToObjectTransformerType
from spring.models.org.springframework.schema.integration import MappingExceptionTypeChannelType
from spring.models.org.springframework.schema.integration import MappingTypeChannelType
from spring.models.org.springframework.schema.integration import MappingValueChannelType
from spring.models.org.springframework.schema.integration import MethodInvokingChannelAdapterTypeChain
from spring.models.org.springframework.schema.integration import ObjectToJsonTransformerType
from spring.models.org.springframework.schema.integration import ObjectToMapTransformerType
from spring.models.org.springframework.schema.integration import PayloadDeserializingTransformerType
from spring.models.org.springframework.schema.integration import PayloadSerializingTransformerType
from spring.models.org.springframework.schema.integration import PayloadTypeRouterTypeChain
from spring.models.org.springframework.schema.integration import Poller
from spring.models.org.springframework.schema.integration import PropertySubElementType
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import RecipientSelectorExpressionChannelType
from spring.models.org.springframework.schema.integration import ResequencerType
from spring.models.org.springframework.schema.integration import RouterTypeChain
from spring.models.org.springframework.schema.integration import ServiceActivatorType
from spring.models.org.springframework.schema.integration import SpecializedTransformerCharsetAwareType
from spring.models.org.springframework.schema.integration import SplitterType
from spring.models.org.springframework.schema.integration import UserDefinedHeaderType


obj = Beans(
    choice=[
        Channel(
            id='pollableInput1',
            choice=QueueType(

            )
        ),
        Channel(
            id='pollableInput2',
            choice=QueueType(

            )
        ),
        Channel(
            id='output',
            choice=QueueType(

            )
        ),
        Channel(
            id='replyOutput',
            choice=QueueType(

            )
        ),
        Chain(
            choice=[
                FilterType(
                    id='filterWithinChain',
                    ref='typeSelector'
                ),
                ServiceActivatorType(
                    id='serviceActivatorWithinChain',
                    ref='testHandler'
                ),
            ],
            output_channel='output',
            input_channel='filterInput',
            id='filterChain'
        ),
        Chain(
            choice=[
                HeaderEnricherType(
                    choice=[
                        HeaderEnricherType.ReplyChannel(
                            ref='replyOutput'
                        ),
                        HeaderEnricherType.CorrelationId(
                            value='ABC'
                        ),
                        UserDefinedHeaderType(
                            value='XYZ',
                            name='testValue'
                        ),
                        UserDefinedHeaderType(
                            ref='testHeaderValue',
                            name='testRef'
                        ),
                    ],
                    id='headerEnricherWithinChain'
                ),
                ServiceActivatorType(
                    ref='testHandler'
                ),
            ],
            input_channel='headerEnricherInput',
            id='headerEnricherChain'
        ),
        Chain(
            choice=[
                FilterType(
                    ref='typeSelector'
                ),
                BasePollerType(
                    fixed_delay='1000'
                ),
                ServiceActivatorType(
                    ref='testHandler'
                ),
            ],
            output_channel='output',
            input_channel='pollableInput1'
        ),
        Chain(
            choice=[
                ServiceActivatorType(
                    ref='testHandler'
                ),
                BasePollerType(
                    ref='topLevelPoller'
                ),
            ],
            output_channel='output',
            input_channel='pollableInput2'
        ),
        Poller(
            fixed_delay='1000',
            id='topLevelPoller'
        ),
        Chain(
            choice=[
                Bean(
                    class_value='org.springframework.integration.config.ChainParserTests$StubHandler'
                ),
            ],
            output_channel='output',
            input_channel='beanInput'
        ),
        Chain(
            choice=[
                AggregatorType(
                    id='aggregatorWithinChain',
                    ref='aggregatorBean',
                    method='aggregate'
                ),
                ChainElementsGroupChain(
                    choice=[
                        FilterType(
                            id='filterWithinNestedChain',
                            ref='typeSelector'
                        ),
                        ServiceActivatorType(
                            ref='testHandler'
                        ),
                        ChainElementsGroupChain(
                            choice=[
                                FilterType(
                                    id='filterWithinDoubleNestedChain',
                                    ref='typeSelector'
                                ),
                            ],
                            id='doubleNestedChain'
                        ),
                    ],
                    id='nestedChain'
                ),
            ],
            output_channel='output',
            input_channel='aggregatorInput',
            id='aggregatorChain'
        ),
        Chain(
            choice=[
                AggregatorType(
                    id='aggregatorWithinChain',
                    ref='aggregatorBean',
                    method='aggregate'
                ),
                ChainElementsGroupChain(
                    choice=[
                        FilterType(
                            id='filterWithinNestedChain',
                            ref='typeSelector'
                        ),
                        ServiceActivatorType(
                            ref='testHandler'
                        ),
                    ],
                    id='nestedChain'
                ),
            ],
            output_channel='output',
            input_channel='aggregator2Input',
            id='aggregatorChain2'
        ),
        Chain(
            choice=[
                PayloadTypeRouterTypeChain(
                    id='payloadTypeRouterWithinChain',
                    mapping=[
                        MappingTypeChannelType(
                            type_value='java.lang.String',
                            channel='strings'
                        ),
                        MappingTypeChannelType(
                            type_value='java.lang.Number',
                            channel='numbers'
                        ),
                    ]
                ),
            ],
            input_channel='payloadTypeRouterInput',
            id='payloadTypeRouterChain'
        ),
        Chain(
            choice=[
                HeaderValueRouterTypeChain(
                    id='headerValueRouterWithinChain',
                    header_name='routingHeader'
                ),
            ],
            input_channel='headerValueRouterInput',
            id='headerValueRouterChain'
        ),
        Chain(
            choice=[
                HeaderValueRouterTypeChain(
                    header_name='routingHeader',
                    mapping=[
                        MappingValueChannelType(
                            value='isString',
                            channel='strings'
                        ),
                        MappingValueChannelType(
                            value='isNumber',
                            channel='numbers'
                        ),
                    ]
                ),
            ],
            input_channel='headerValueRouterWithMappingInput'
        ),
        Chain(
            choice=[
                ClaimCheckInTypeChain(
                    id='claimCheckInWithinChain'
                ),
                ClaimCheckOutTypeChain(
                    id='claimCheckOutWithinChain'
                ),
            ],
            output_channel='claimCheckOutput',
            input_channel='claimCheckInput',
            id='chainWithClaimChecks'
        ),
        Channel(
            id='claimCheckOutput',
            choice=QueueType(

            )
        ),
        Chain(
            choice=[
                FilterType(
                    ref='typeSelector'
                ),
                ServiceActivatorType(
                    ref='testHandler'
                ),
            ],
            output_channel='output',
            send_timeout='9876',
            input_channel='chainWithSendTimeoutInput',
            id='chainWithSendTimeout'
        ),
        Chain(
            choice=[
                MethodInvokingChannelAdapterTypeChain(
                    id='outboundChannelAdapterWithinChain',
                    ref='testConsumer'
                ),
            ],
            input_channel='outboundChannelAdapterChannel',
            id='outboundChain'
        ),
        Chain(
            choice=[
                SpecializedTransformerCharsetAwareType(
                    charset='cp1251'
                ),
                ExpressionOrInnerEndpointDefinitionAware(
                    id='transformerWithinChain',
                    expression_attribute='payload.toUpperCase()'
                ),
                LoggingChannelAdapterTypeChain(
                    id='loggingChannelAdapterWithinChain',
                    level=LoggingLevel.WARN
                ),
            ],
            input_channel='loggingChannelAdapterChannel',
            id='logChain'
        ),
        Bean(
            id='jsonObjectMapper',
            choice=[
                ConstructorArg(
                    type_value='java.lang.Class',
                    value_attribute='org.springframework.integration.support.json.JsonObjectMapper'
                ),
            ],
            class_value='org.mockito.Mockito',
            factory_method='mock'
        ),
        Chain(
            choice=[
                SplitterType(
                    id='splitterWithinChain'
                ),
                ResequencerType(
                    id='resequencerWithinChain'
                ),
                EnricherType(
                    property=[
                        PropertySubElementType(
                            name='foo',
                            value='bar'
                        ),
                    ],
                    requires_reply=False,
                    id='enricherWithinChain'
                ),
                HeaderFilterType(
                    header_names='foo',
                    id='headerFilterWithinChain'
                ),
                PayloadSerializingTransformerType(
                    id='payloadSerializingTransformerWithinChain'
                ),
                PayloadDeserializingTransformerType(
                    id='payloadDeserializingTransformerWithinChain'
                ),
                InnerGatewayType(
                    id='gatewayWithinChain',
                    request_channel='strings',
                    request_timeout='1000',
                    reply_channel='numbers',
                    reply_timeout='100'
                ),
                SpecializedTransformerCharsetAwareType(
                    id='objectToStringTransformerWithinChain'
                ),
                ObjectToMapTransformerType(
                    id='objectToMapTransformerWithinChain',
                    flatten='false',
                    object_mapper='jsonObjectMapper'
                ),
                MapToObjectTransformerType(
                    type_value='org.springframework.integration.config.ChainParserTests$FooPojo',
                    id='mapToObjectTransformerWithinChain'
                ),
                ObjectToJsonTransformerType(
                    id='objectToJsonTransformerWithinChain'
                ),
                JsonToObjectTransformerType(
                    type_value='org.springframework.integration.config.ChainParserTests$FooPojo',
                    id='jsonToObjectTransformerWithinChain'
                ),
                ControlBusType(
                    id='controlBusWithinChain'
                ),
                RouterTypeChain(
                    id='routerWithinChain',
                    expression_attribute='foo'
                ),
            ],
            input_channel='subComponentsIdSupport1Channel',
            id='subComponentsIdSupport1'
        ),
        Chain(
            choice=[
                ExceptionTypeRouterTypeChain(
                    id='exceptionTypeRouterWithinChain',
                    mapping=[
                        MappingExceptionTypeChannelType(
                            exception_type='org.springframework.integration.MessageRejectedException',
                            channel='numbers'
                        ),
                    ]
                ),
            ],
            input_channel='subComponentsIdSupport2Channel',
            id='exceptionTypeRouterChain'
        ),
        Chain(
            choice=[
                ChainElementsGroupRecipientListRouter(
                    id='recipientListRouterWithinChain',
                    recipient=[
                        RecipientSelectorExpressionChannelType(
                            channel='strings'
                        ),
                        RecipientSelectorExpressionChannelType(
                            channel='numbers'
                        ),
                    ]
                ),
            ],
            input_channel='subComponentsIdSupport3Channel',
            id='recipientListRouterChain'
        ),
        Chain(
            choice=[
                ExpressionOrInnerEndpointDefinitionAware(
                    id='transformerReplyRequired',
                    expression_attribute='null'
                ),
            ],
            input_channel='chainReplyRequiredChannel',
            id='chainReplyRequired'
        ),
        Chain(
            choice=[
                FilterType(
                    id='filterMessageRejectedException',
                    expression_attribute='false',
                    throw_exception_on_rejection=True
                ),
            ],
            input_channel='chainMessageRejectedExceptionChannel',
            id='chainMessageRejectedException'
        ),
        Bean(
            id='testConsumer',
            class_value='org.springframework.integration.config.TestConsumer'
        ),
        Channel(
            id='strings',
            choice=QueueType(

            )
        ),
        Channel(
            id='numbers',
            choice=QueueType(

            )
        ),
        Bean(
            id='aggregatorBean',
            class_value='org.springframework.integration.config.ChainParserTests$StubAggregator'
        ),
        Bean(
            id='testHeaderValue',
            choice=[
                ConstructorArg(
                    value_attribute='123'
                ),
            ],
            class_value='java.lang.Integer'
        ),
        Bean(
            id='typeSelector',
            choice=[
                ConstructorArg(
                    value_attribute='java.lang.String'
                ),
            ],
            class_value='org.springframework.integration.selector.PayloadTypeSelector'
        ),
        Bean(
            id='testHandler',
            choice=[
                ConstructorArg(
                    value_attribute='1'
                ),
                Property(
                    name='replyMessageText',
                    value_attribute='foo'
                ),
            ],
            class_value='org.springframework.integration.config.TestHandler'
        ),
        Bean(
            id='messageStore',
            class_value='org.springframework.integration.store.SimpleMessageStore'
        ),
        Chain(
            choice=[
                HeaderEnricherType(
                    choice=[
                        HeaderEnricherType.ReplyChannel(
                            expression_attribute='headers.myReplyChannel'
                        ),
                    ]
                ),
            ],
            input_channel='chainWithNoOutputChannel',
            id='chainWithNoOutput'
        ),
        Chain(
            choice=[
                ExpressionOrInnerEndpointDefinitionAware(
                    expression_attribute='headers.myMessage'
                ),
            ],
            input_channel='chainWithTransformNoOutputChannel',
            id='chainWithTransformNoOutput'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
