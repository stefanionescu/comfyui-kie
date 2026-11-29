"""Messages for rejected local HTTP requests."""

CLEAR_KEY_BODY = 'Send no content when clearing the saved key.'

JSON_DUPLICATE_KEY = 'The request repeats a field name.'

JSON_MAPPING = 'Send a JSON object.'

JSON_SYNTAX = 'The request is not valid JSON.'

JSON_TYPE = 'Send the request as application/json.'

JSON_VALUES = 'The request holds values JSON cannot carry.'

LOCAL_CONNECTION_REQUIRED = 'The KIE settings require a local, same-origin ComfyUI connection.'

SETTINGS_REVISION_REQUIRED = 'Send the settings revision you read together with the changed settings.'

SINGLE_KEY_REQUIRED = 'Send one api_key text field.'

__all__ = [
    'CLEAR_KEY_BODY',
    'JSON_DUPLICATE_KEY',
    'JSON_MAPPING',
    'JSON_SYNTAX',
    'JSON_TYPE',
    'JSON_VALUES',
    'LOCAL_CONNECTION_REQUIRED',
    'SETTINGS_REVISION_REQUIRED',
    'SINGLE_KEY_REQUIRED',
]
