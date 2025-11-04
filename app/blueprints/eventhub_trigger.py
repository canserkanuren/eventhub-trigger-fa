import logging

import azure.functions as func


blueprint = func.Blueprint()

@blueprint.function_name(name="EventHubTriggerFunction")
@blueprint.event_hub_message_trigger(
    arg_name="azeventhub",
    event_hub_name="eh1",
    connection="EventHubTriggerEventHubConnectionString"
)
@blueprint.event_hub_output(
    arg_name="output_eventhub",
    event_hub_name="eh2",
    connection="EventHubTriggerEventHubConnectionString"
)
def eventhub_trigger(azeventhub: func.EventHubEvent, output_eventhub: func.Out[str]) -> None:
    logging.info('Python EventHub trigger processed an event: %s',
                azeventhub.get_body().decode('utf-8'))
    output_eventhub.set(azeventhub.get_body().decode('utf-8'))
