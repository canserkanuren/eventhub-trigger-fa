import azure.functions as func

blueprint = func.Blueprint()


@blueprint.function_name(name="HttpTriggerFunction")
@blueprint.route(
    route="http_trigger",
    methods=["GET"],
)
@blueprint.event_hub_output(
    arg_name="output_eventhub",
    event_hub_name="eh1",
    connection="HttpTriggerEventHubConnectionString"
)
def http_trigger(req: func.HttpRequest, output_eventhub: func.Out[str]) -> func.HttpResponse:
    name = req.params.get("name", "Default Name")

    output_eventhub.set(f"Hello, {name}!")

    return func.HttpResponse(f"Hello, {name}!")