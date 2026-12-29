---
name: domains
description: "The owner's rules for domains, host names, redirects, DNS and mail addresses. Use when naming a host, adding a domain or a DNS record, choosing where an app, its docs or its landing page live, or when a site sends mail."
license: Apache-2.0
---

# domains

Adds to `cloudflare`, `website` and `landing-page` of the plugin `ostendorf-cloud-skills`. Where they differ, this skill wins.

## Names

- Hardware and servers are on `ostendorf.systems`, services on `ostendorf.cloud`.
- A host name names the product or what the service does, whichever is clearer: `s3.`, `registry.`.
- A service has one name, no second one on another domain.
- A new host name: ask the owner.
- An old `ostendorf.systems` name of a service needs no redirect.
- A name that was public once keeps working as a redirect.
- Every apex domain of a website answers on `www` too.
- Several domains for one thing: one is the main domain, the others and the old ones redirect to it.

## Hosts of a product

- A larger web app has its own landing page on `<domain>`. The app is on `app.<domain>`.
- A small app has no landing page and no `app.` host.
- Documentation is on `docs.<domain>`. When the product is itself a subdomain, it is on `<domain>/docs`.
- A larger web app whose product is itself a subdomain: no rule for the app host yet. Ask the owner.

## DNS

- Records go through the Cloudflare proxy where possible. Reason: protection and usage statistics.
- A service with uploads of more than 100 MB does not go through the proxy.
- Each DNS name is kept in one place only.
- A proxied name: only in Cloudflare.
- A purely internal service: only in the router, with a publicly trusted certificate.
- Exception to one place: a service with such uploads may also be reached directly at home.

## Mail

- Every domain has an MX record to the owner's mail server, also a domain without a site.
- Every domain has a wildcard alias to the owner's personal mailbox. Its address is not in a public repository.
- Extra mailboxes only where the owner wants them.
- A site that sends mail uses `no-reply@<domain of the app>`. SMTP settings and the name of the sender: skill `go`.
