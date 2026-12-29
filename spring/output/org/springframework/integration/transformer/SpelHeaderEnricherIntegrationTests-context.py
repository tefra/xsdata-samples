from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import HeaderEnricher
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import UserDefinedHeaderType


obj = Beans(
    choice=[
        Channel(
            id='output',
            choice=QueueType(

            )
        ),
        HeaderEnricher(
            choice=[
                UserDefinedHeaderType(
                    expression_attribute='2 ^ 3',
                    name='testHeader'
                ),
            ],
            output_channel='output',
            input_channel='simpleInput'
        ),
        HeaderEnricher(
            choice=[
                UserDefinedHeaderType(
                    overwrite=True,
                    expression_attribute='headers.num ^ @testBean.value',
                    name='num'
                ),
            ],
            output_channel='output',
            input_channel='beanResolvingInput'
        ),
        HeaderEnricher(
            choice=[
                UserDefinedHeaderType(
                    expression_attribute='headers.num / 0',
                    name='num'
                ),
            ],
            output_channel='output',
            input_channel='expressionNotExecutedInput'
        ),
        HeaderEnricher(
            choice=[
                UserDefinedHeaderType(
                    overwrite=False,
                    expression_attribute='null',
                    name='num'
                ),
            ],
            should_skip_nulls=False,
            output_channel='output',
            input_channel='headerNotRemovedInput'
        ),
        HeaderEnricher(
            choice=[
                UserDefinedHeaderType(
                    expression_attribute='null',
                    name='num'
                ),
            ],
            default_overwrite=True,
            should_skip_nulls=False,
            output_channel='output',
            input_channel='headerRemovedInput'
        ),
        Bean(
            id='testBean',
            class_value='org.springframework.integration.transformer.SpelHeaderEnricherIntegrationTests$TestBean'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/integration https://www.springframework.org/schema/integration/spring-integration.xsd   http://www.springframework.org/schema/beans https://www.springframework.org/schema/beans/spring-beans.xsd',
    }
)
