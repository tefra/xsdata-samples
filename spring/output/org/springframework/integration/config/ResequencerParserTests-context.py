from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import QueueType
from spring.models.org.springframework.schema.integration import Resequencer


obj = Beans(
    choice=[
        Channel(
            id='inputChannel'
        ),
        Channel(
            id='outputChannel',
            choice=QueueType(
                capacity='5'
            )
        ),
        Channel(
            id='discardChannel',
            choice=QueueType(
                capacity='5'
            )
        ),
        Resequencer(
            id='defaultResequencer',
            input_channel='inputChannel'
        ),
        Channel(
            id='inputChannel2'
        ),
        Channel(
            id='inputChannel3'
        ),
        Channel(
            id='inputChannel4'
        ),
        Channel(
            id='inputChannel5'
        ),
        Channel(
            id='inputChannel6'
        ),
        Resequencer(
            id='completelyDefinedResequencer',
            discard_channel='discardChannel',
            send_partial_result_on_expiry='true',
            empty_group_min_timeout='60000',
            release_partial_sequences='true',
            output_channel='outputChannel',
            send_timeout='86420000',
            input_channel='inputChannel2'
        ),
        Resequencer(
            id='resequencerWithCorrelationStrategyRefOnly',
            correlation_strategy='testCorrelationStrategy',
            input_channel='inputChannel3'
        ),
        Resequencer(
            id='resequencerWithCorrelationStrategyRefAndMethod',
            correlation_strategy='testCorrelationStrategyPojo',
            correlation_strategy_method='foo',
            input_channel='inputChannel4'
        ),
        Resequencer(
            id='resequencerWithReleaseStrategyRefOnly',
            release_strategy='testReleaseStrategy',
            input_channel='inputChannel5'
        ),
        Resequencer(
            id='resequencerWithReleaseStrategyRefAndMethod',
            release_strategy='testReleaseStrategyPojo',
            release_strategy_method='bar',
            expire_groups_upon_timeout=True,
            input_channel='inputChannel6'
        ),
        Bean(
            id='testCorrelationStrategy',
            class_value='org.springframework.integration.config.ResequencerParserTests$TestCorrelationStrategy'
        ),
        Bean(
            id='testCorrelationStrategyPojo',
            class_value='org.springframework.integration.config.ResequencerParserTests$TestCorrelationStrategyPojo'
        ),
        Bean(
            id='testReleaseStrategy',
            class_value='org.springframework.integration.config.ResequencerParserTests$TestReleaseStrategy'
        ),
        Bean(
            id='testReleaseStrategyPojo',
            class_value='org.springframework.integration.config.ResequencerParserTests$TestReleaseStrategyPojo'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
