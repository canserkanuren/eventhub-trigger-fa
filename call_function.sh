#!/bin/bash

curl \
-vvv \
-H "x-functions-key: " \
https://eh-trigger-fa-hvamh7gsgab9f6ag.francecentral-01.azurewebsites.net/api/http_trigger

curl \
-vvv \
-H "x-functions-key: " \
https://eh-trigger-mi-fa-c2c3hnhxfta2c2eb.francecentral-01.azurewebsites.net/api/http_trigger