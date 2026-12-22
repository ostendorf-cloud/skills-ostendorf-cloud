---
name: monitoring-place
description: "What of the owner is monitored, where alerts and dashboards live, and what the status page shows. Use when adding a service or hardware, an alert, a dashboard, a monitor or a status page entry."
license: Apache-2.0
---

# monitoring-place

Adds to `alerts`, `dashboards` and `service-operations` of the plugin `ostendorf-cloud-skills`.

## What is monitored

- Every service and all hardware send metrics and logs to the central monitoring, traces where possible.
- Every service is watched by Uptime Kuma.

## Alerts and dashboards

- Build them by hand where they help. Do not take them over as delivered.
- Alerts and dashboards of a service live in its repository and come with its chart.
- Those of the platform and those across services live in the repository `infrastructure`.

## Status page

- The public page may show hardware by its host name. What it never shows: `public-text`.
- A service that must not be known in public is only on the private page.
