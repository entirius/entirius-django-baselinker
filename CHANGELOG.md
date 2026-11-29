# Changelog

## 2.0.2 — 2026-11-29

- The app is listed in the module registry: its AppConfig sets `is_volkanos = True`, so django-munin's
  `GET /api/munin/v2/` reports it under the key `baselinker`. Before, the registry left it out although it was
  installed. Its label there and in the Django admin is "BaseLinker" (was "Django_Baselinker").
- Request timeout: `BaselinkerClient` passes a timeout to every API request, from the new setting
  `BASELINKER_TIMEOUT_S` (seconds, default 30). Before, a request had no timeout.
