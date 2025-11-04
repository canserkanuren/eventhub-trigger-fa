import azure.functions as func

from .blueprints.eventhub_trigger import blueprint as eventhub_trigger_blueprint
from .blueprints.http_trigger import blueprint as http_trigger_blueprint

app = func.FunctionApp()


app.register_blueprint(eventhub_trigger_blueprint)
app.register_blueprint(http_trigger_blueprint)