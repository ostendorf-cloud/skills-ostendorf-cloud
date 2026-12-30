---
name: data-location
description: "Where data, servers, backups and code of the owner may live, and which buckets are mirrored. Use when choosing a place for data, a server, a backup or a bucket."
license: Apache-2.0
---

# data-location

- Data lives on the owner's NAS or in the homelab where possible.
- Servers and backups are with a provider in Germany.
- A place elsewhere in the EU is an exception. A comment in the code gives its reason.
- Public code may live on GitHub.
- Data that lives only in a Hetzner bucket is mirrored between Nuremberg and Falkenstein. Reason: the buckets fail now and then.
- A bucket that only holds a backup may stay in one region.

## Backups

- Everything has a backup at two places.
- A backup at a provider, also at Hetzner, is encrypted where the tool allows it. A backup that
  cannot be encrypted is named as an exception, with the reason.
- A service at home: on the NAS, which copies to the Storage Box at Hetzner.
- A service at Hetzner: in a bucket there and on the NAS.

## Apart from the rest

- Uptime Kuma runs at Oracle, apart from everything else.
- The mail server runs at Hetzner, apart from everything else. Reason: the mail server must always be reachable and must not depend on the rest.
