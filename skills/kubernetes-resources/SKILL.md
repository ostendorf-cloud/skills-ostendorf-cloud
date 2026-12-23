---
name: kubernetes-resources
description: "Whether a Kubernetes resource becomes OpenTofu code or a Helm chart, and where CRDs are installed. Use when adding or changing a Kubernetes resource, a CRD, a helm_release or a chart, in OpenTofu or Helm."
license: Apache-2.0
---

# kubernetes-resources

Adds to `opentofu`, `helm-chart` and `kubernetes` of the plugin `ostendorf-cloud-skills`. Where a chart lives: `shared-files`.

## Provider or chart

- A small configuration resource is written in OpenTofu with the provider `kubernetes`. A custom resource uses `kubernetes_manifest`.
- Only something larger that is also worth reusing becomes an own chart. Reason: a chart for every small thing filled the repository `charts` with clutter.
- `helm_release` uses a chart from its published place, also the chart of a third party.

## CRDs

- CRDs are always installed with the chart `install-crds`, in the root module `kubernetes-crds/`. It is applied before the others.
- A chart that brings its own CRDs has them switched off where it can.
- Everything else in the cluster is in the root module `kubernetes/`, so the provider can plan every custom resource.

## Never

- An inline chart in the repository `infrastructure`: no chart directory, no local path in `helm_release`. One that is still there is no example to follow.
- A chart that only renders the manifests it gets as values.
- A root module for the cluster named after the home.
