/**
Formats accepted from the local ComfyUI API.
*/
export const browserPatterns = {
    revision: /^[a-f0-9]{64}$/,
    settingName: /^[a-z][a-z_]+$/,
} as const;
