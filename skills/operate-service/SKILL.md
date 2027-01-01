---
name: operate-service
description: "How the owner's services are reached, signed in to, managed and staged. Use when deploying a service, choosing its sign-in or whether it is public, adding a stage deployment, or setting up an account at a platform."
license: Apache-2.0
---

# operate-service

Adds to `service-operations`, `opentofu` and `release-candidate` of the plugin `ostendorf-cloud-skills`. Monitoring: `monitoring-place`. Backups: `data-location`. Hosts: `domains`.

## Access

- Sign-in goes through Keycloak with OIDC wherever possible.
- A service that need not be public is behind the VPN. Exception: a service that phone apps need.

## Management

- Everything is managed as code, accounts at other platforms too. Without a provider, writing one is an option.
- Where own software does not pay off, use the n8n instance.

## Hosts and programs

- The web app is at `app.<domain>`, its API at `api.<domain>` and the MCP server at `api.<domain>/mcp`. No app serves its API below the app host, once it has moved.
- An app with an API worth scripting gets a command line tool. It comes before an MCP server, which offers a subset of it. Help in an app names no AI vendor.

## Stage

- A large tool gets a second deployment where it is worth it. Reason: it doubles database and web server.
- It is called `stage`, never `staging`.
- Its hosts are `stage.<domain>`, `stage-app.<domain>` and `stage-api.<domain>`.
- Update stage first. Update production only when all is well on stage.
- `windkraft` has a stage.
