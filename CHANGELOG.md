# Changelog

## Unreleased

- Request timeout: `BaselinkerClient` passes a timeout to every API request, from the new setting
  `BASELINKER_TIMEOUT_S` (seconds, default 30). Before, a request had no timeout.
