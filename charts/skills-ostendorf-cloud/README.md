# skills-ostendorf-cloud chart

The documentation of skills-ostendorf-cloud, served by static-server.

The image starts from the static-server base image, so the site runs read-only as user 65532 and needs no volume. The public address and the links of the footer are settings of the running image, so one image runs on every host.

No routing resource is created by default. Turn on `ingressEnabled` or `httpRouteEnabled` and set `ingressHost`.

```sh
helm install docs oci://ghcr.io/ostendorf-cloud/charts/skills-ostendorf-cloud \
  --version <version> \
  --set ingressEnabled=true \
  --set ingressHost=docs.example.com \
  --set imprintUrl=https://example.com/imprint \
  --set privacyUrl=https://example.com/privacy
```

## Values

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| additionalAnnotations | object | `{}` | Annotations of every resource and of the pods. |
| additionalLabels | object | `{}` | Labels of every resource and of the pods. A label of the chart wins over one with the same key. |
| affinity | object | `{}` | Affinity. |
| behindTlsProxy | bool | `false` | A proxy ends TLS in front of the server. The server then sends `Strict-Transport-Security`. |
| extraEnv | list | `[]` | Extra environment variables of the container, as a list of Kubernetes `env` entries. A name that the chart sets itself, any `STATIC_SERVER_` name except `STATIC_SERVER_VAR_*`, and `GODEBUG` fail the install. Use the values of the chart for these settings. |
| extraVolumeMounts | list | `[]` | Extra volume mounts of the container. |
| extraVolumes | list | `[]` | Extra volumes of the pod. |
| fullnameOverride | string | `""` | Override of the base name of the resources. |
| hardeningEnabled | bool | `true` | Container hardening: user 65532 that is not root, read-only root file system, no capabilities, no privilege escalation and seccomp `RuntimeDefault`. Turn it off only when your platform needs other settings, for example a user that it assigns. With it off the chart sets no security context of its own and `podSecurityContext` and `securityContext` apply. With it on they must be empty, and the schema rejects any other value. |
| httpRouteAnnotations | object | `{}` | Annotations of the HTTPRoute. |
| httpRouteEnabled | bool | `false` | Create an HTTPRoute of the Gateway API. It needs `ingressHost`. |
| httpRouteParentRefs | list | `[]` | Parent references of the HTTPRoute, as a list of `{name, namespace, sectionName}`. |
| imageDigest | string | `""` | Image digest, for example `sha256:...`. It wins over the tag. |
| imagePullPolicy | string | `"IfNotPresent"` | Image pull policy. |
| imagePullSecrets | list | `[]` | Secrets for pulling the image, as a list of `{name: secret}`. |
| imageRepository | string | `"ghcr.io/ostendorf-cloud/skills-ostendorf-cloud-docs"` | Image repository. |
| imageTag | string | `""` | Image tag. Empty means the `appVersion` of the chart. |
| imprintUrl | string | `""` | Address of the imprint, hosted by you. The footer links it. Empty means no link. |
| ingressAnnotations | object | `{}` | Annotations of the Ingress. |
| ingressClassName | string | `""` | Ingress class name. Empty means the default class of the cluster. |
| ingressEnabled | bool | `false` | Create an Ingress. It needs `ingressHost`. |
| ingressHost | string | `""` | Host of the Ingress and the HTTPRoute. Empty means no route. |
| ingressPath | string | `""` | Path prefix on the host. Empty means the root of the host. |
| ingressTlsSecret | string | `""` | Name of the TLS Secret of the Ingress. A Secret of the type `kubernetes.io/tls`. |
| logLevel | string | `"info"` | Log level: `debug`, `info`, `warn` or `error`. |
| metricsEnabled | bool | `false` | Serve Prometheus metrics at `/metrics` on port 9091 of the ClusterIP Service `<fullname>-metrics`. The chart limits the base name to 55 characters and removes a trailing hyphen. It creates no external metrics route. Without an enforced ingress policy, any client that can reach the listener can scrape it without authentication. |
| nameOverride | string | `""` | Override of the chart name. |
| networkPolicyEnabled | bool | `false` | Create a NetworkPolicy. It restricts ingress only, the server makes no outbound call. |
| networkPolicyIngressFrom | list | `[]` | `from` entries for the site port. Empty allows every source. |
| networkPolicyMetricsFrom | list | `[]` | When `networkPolicyEnabled` and `metricsEnabled` are true, allow these peers to scrape metrics. For example, `[{namespaceSelector: {matchLabels: {kubernetes.io/metadata.name: monitoring}}}]` allows collectors in the monitoring namespace. An empty list grants no metrics access through this policy. |
| nodeSelector | object | `{}` | Node selector. |
| podAnnotations | object | `{}` | Annotations of the pod. |
| podLabels | object | `{}` | Labels of the pod. |
| podSecurityContext | object | `{}` | Security context of the pod. It applies only when `hardeningEnabled` is `false`. |
| priorityClassName | string | `""` | Priority class of the pod. |
| privacyUrl | string | `""` | Address of the privacy policy, hosted by you. Empty means no link. |
| publicUrl | string | `""` | Public address of the site, without a trailing slash, for example `https://docs.example.com`. Canonical links, the sitemap and `robots.txt` carry it. Empty builds it from `ingressHost` and `ingressTlsSecret`, and without a host the image keeps its default. |
| replicaCount | int | `1` | Number of pods. |
| resources | object | `{}` | Resources of the container. Empty means none are set. For example `{requests: {cpu: 10m, memory: 16Mi}, limits: {memory: 64Mi}}`. |
| securityContext | object | `{}` | Security context of the container. It applies only when `hardeningEnabled` is `false`. |
| serviceAccountAnnotations | object | `{}` | Annotations of the ServiceAccount. |
| serviceAccountCreate | bool | `true` | Create a ServiceAccount. With `false` the pods use `serviceAccountName`, or `default`. |
| serviceAccountName | string | `""` | Name of the ServiceAccount. Empty means the generated name. |
| serviceAnnotations | object | `{}` | Annotations of the site Service. |
| serviceType | string | `"ClusterIP"` | Type of the site Service. |
| shutdownDrainSeconds | int | `5` | Seconds that a pod keeps serving after its termination starts, as a `preStop` sleep, so that the routes can drop it. The grace period is this value plus 30 seconds. `0` means no sleep. |
| testImage.digest | string | `"sha256:7e4453d5b75226300a567e6b7b865d8c0da503d1550bbf5cd57849d69c8d9d4c"` | Digest of the test image. The default pins the tag. Renovate keeps all three values current. |
| testImage.repository | string | `"curlimages/curl"` | Repository of the image of `helm test`, a small image with `curl`. The test pod requests the Service with it. |
| testImage.tag | string | `"8.24.0"` | Tag of the test image. |
| tolerations | list | `[]` | Tolerations. |
| topologySpreadConstraints | list | `[]` | Topology spread constraints of the pod. |
