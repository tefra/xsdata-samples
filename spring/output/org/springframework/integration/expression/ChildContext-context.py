from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.beans import Ref
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import SpelFunction
from spring.models.org.springframework.schema.integration import SpelPropertyAccessors
from spring.models.org.springframework.schema.integration import Transformer


obj = Beans(
    choice=[
        Bean(
            id='barString',
            choice=[
                ConstructorArg(
                    value_attribute='bar'
                ),
            ],
            class_value='java.lang.String'
        ),
        Transformer(
            expression_attribute='@foo + @barString',
            output_channel='output',
            input_channel='input'
        ),
        Transformer(
            expression_attribute='payload.toUpperCase()',
            output_channel='output',
            input_channel='fromParentToChild'
        ),
        Channel(
            id='output',
            choice=QueueType(

            )
        ),
        Bean(
            class_value='org.springframework.integration.expression.ParentContextTests$Foo'
        ),
        SpelFunction(
            id='bar',
            class_value='org.springframework.integration.expression.ParentContextTests$Bar',
            method='bar'
        ),
        SpelFunction(
            id='barChild',
            class_value='org.springframework.integration.expression.ParentContextTests$Bar',
            method='bar'
        ),
        SpelFunction(
            id='jsonPath',
            class_value='org.springframework.integration.expression.ParentContextTests$Bar',
            method='bar'
        ),
        SpelPropertyAccessors(
            bean_or_ref=[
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
            id='messageBuilderFactory',
            class_value='org.springframework.integration.support.MutableMessageBuilderFactory'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
