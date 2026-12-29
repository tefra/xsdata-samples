from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Splitter


obj = Beans(
    choice=[
        Channel(
            id='output',
            choice=QueueType(

            )
        ),
        Splitter(
            expression_attribute='payload.numbers.?[#this<5]',
            output_channel='output',
            input_channel='simpleInput'
        ),
        Splitter(
            expression_attribute="payload.split(' ')",
            output_channel='output',
            input_channel='dups'
        ),
        Splitter(
            expression_attribute='@testBean.split(payload)',
            output_channel='output',
            input_channel='beanResolvingInput'
        ),
        Splitter(
            ref='testBean',
            method='splitIterator',
            output_channel='output',
            input_channel='iteratorInput'
        ),
        Bean(
            id='testBean',
            class_value='org.springframework.integration.splitter.SpelSplitterIntegrationTests$TestBean'
        ),
        Splitter(
            expression_attribute='@testBean.splitIterator(payload)',
            output_channel='output',
            input_channel='spelIteratorInput'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
