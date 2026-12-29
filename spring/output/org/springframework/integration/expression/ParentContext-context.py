from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.beans import Entry
from spring.models.org.springframework.schema.beans import Map
from spring.models.org.springframework.schema.beans import Property
from spring.models.org.springframework.schema.beans import Ref
from spring.models.org.springframework.schema.integration import Chain
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import ExpressionOrInnerEndpointDefinitionAware
from spring.models.org.springframework.schema.integration import JsonResultTypeEnumeration
from spring.models.org.springframework.schema.integration import ObjectToJsonTransformerType
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import ServiceActivatorType
from spring.models.org.springframework.schema.integration import SpelFunction
from spring.models.org.springframework.schema.integration import SpelPropertyAccessors
from spring.models.org.springframework.schema.integration import Transformer


obj = Beans(
    choice=[
        Bean(
            id='foo',
            choice=[
                ConstructorArg(
                    value_attribute='foo'
                ),
            ],
            class_value='java.lang.String'
        ),
        Transformer(
            expression_attribute='@foo',
            output_channel='parentOut',
            input_channel='parentIn'
        ),
        Channel(
            id='parentOut',
            choice=QueueType(

            )
        ),
        Channel(
            id='fromParentToChild'
        ),
        Bean(
            class_value='org.springframework.integration.expression.ParentContextTests$Foo'
        ),
        Bean(
            class_value='org.springframework.integration.expression.ParentContextTests$Foo'
        ),
        Bean(
            id='integrationEvaluationContext',
            choice=[
                Property(
                    choice=Map(
                        entry=[
                            Entry(
                                key_attribute='fooFunc',
                                value_attribute="#{T(org.springframework.integration.expression.ParentContextTests$Bar).getMethod('bar', T(Object))}"
                            ),
                        ]
                    ),
                    name='functions'
                ),
            ],
            class_value='org.springframework.integration.config.IntegrationEvaluationContextFactoryBean'
        ),
        SpelFunction(
            id='bar',
            class_value='org.springframework.integration.expression.ParentContextTests$Bar',
            method='bar'
        ),
        SpelFunction(
            id='barParent',
            class_value='org.springframework.integration.expression.ParentContextTests$Bar',
            method='bar'
        ),
        SpelPropertyAccessors(
            bean_or_ref=[
                Ref(
                    bean='parentJsonPropertyAccessor'
                ),
                Ref(
                    bean='jsonPropertyAccessor'
                ),
            ]
        ),
        Bean(
            id='jsonPropertyAccessor',
            class_value='org.springframework.integration.json.JacksonPropertyAccessor'
        ),
        Bean(
            id='parentJsonPropertyAccessor',
            class_value='org.springframework.integration.json.JacksonPropertyAccessor'
        ),
        Bean(
            id='barService',
            class_value='org.springframework.integration.expression.ParentContextTests$Bar'
        ),
        Chain(
            choice=[
                ObjectToJsonTransformerType(
                    result_type=JsonResultTypeEnumeration.NODE
                ),
                ExpressionOrInnerEndpointDefinitionAware(
                    expression_attribute='payload.firstName'
                ),
                ServiceActivatorType(
                    ref='barService',
                    method='testJsonNodeToStringConverter'
                ),
            ],
            output_channel='testJsonNodeToStringConverterOutputChannel',
            input_channel='testJsonNodeToStringConverterInputChannel'
        ),
        Channel(
            id='testJsonNodeToStringConverterOutputChannel',
            choice=QueueType(

            )
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
