az role assignment create \
  --role "Azure Event Hubs Data Receiver" \
  --assignee $ASSIGNEE \
  --scope /subscriptions/$SUBSCRIPTION_ID/resourceGroups/eh-trigger-rg

az role assignment create \
  --role "Azure Event Hubs Data Sender" \
  --assignee $ASSIGNEE \
  --scope /subscriptions/$SUBSCRIPTION_ID/resourceGroups/eh-trigger-rg

az role assignment create \
  --role "Azure Event Hubs Data Receiver" \
  --assignee $ASSIGNEE \
  --scope /subscriptions/$SUBSCRIPTION_ID/resourceGroups/eh-trigger-rg/providers/Microsoft.EventHub/namespaces/eh-trigger-eh-2


