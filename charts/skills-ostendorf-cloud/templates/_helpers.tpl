{{/* SPDX-License-Identifier: Apache-2.0 */}}
{{/* The chart name. */}}
{{- define "skills-ostendorf-cloud.name" -}}
{{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/* The base of every resource name. A release name may have dots, which a Service name does not
allow, so they become dashes. */}}
{{- define "skills-ostendorf-cloud.fullname" -}}
{{- if .Values.fullnameOverride }}
{{- .Values.fullnameOverride | trunc 63 | trimSuffix "-" }}
{{- else }}
{{- $name := default .Chart.Name .Values.nameOverride }}
{{- if contains $name .Release.Name }}
{{- .Release.Name | replace "." "-" | trunc 63 | trimSuffix "-" }}
{{- else }}
{{- printf "%s-%s" .Release.Name $name | replace "." "-" | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- end }}
{{- end }}

{{- define "skills-ostendorf-cloud.chart" -}}
{{- printf "%s-%s" .Chart.Name .Chart.Version | replace "+" "_" | trunc 63 | trimSuffix "-" }}
{{- end }}

{{- define "skills-ostendorf-cloud.selectorLabels" -}}
app.kubernetes.io/name: {{ include "skills-ostendorf-cloud.name" . }}
app.kubernetes.io/instance: {{ .Release.Name | quote }}
app.kubernetes.io/component: docs
{{- end }}

{{/* The selector labels of the test pod. Another component, so the Service never selects it. */}}
{{- define "skills-ostendorf-cloud.testSelectorLabels" -}}
app.kubernetes.io/name: {{ include "skills-ostendorf-cloud.name" . }}
app.kubernetes.io/instance: {{ .Release.Name | quote }}
app.kubernetes.io/component: test
{{- end }}

{{/* Merges maps, a later one wins. Argument: a list of maps. */}}
{{- define "skills-ostendorf-cloud.mergeMaps" -}}
{{- $merged := dict }}
{{- range . }}{{ range $key, $value := . }}{{ $_ := set $merged $key $value }}{{ end }}{{ end }}
{{- with $merged }}{{ toYaml . }}{{ end }}
{{- end }}

{{/* The labels of a resource. The labels of the chart win. Argument: dict "root" ., with "extra" for
the labels of the pod and "selector" for another selector than the one of the site. */}}
{{- define "skills-ostendorf-cloud.labels" -}}
{{- $selector := include (printf "skills-ostendorf-cloud.%s" (default "selectorLabels" .selector)) .root | fromYaml }}
{{- $chart := dict "helm.sh/chart" (include "skills-ostendorf-cloud.chart" .root) "app.kubernetes.io/version" .root.Chart.AppVersion "app.kubernetes.io/managed-by" .root.Release.Service }}
{{- include "skills-ostendorf-cloud.mergeMaps" (list .root.Values.additionalLabels .extra $chart $selector) }}
{{- end }}

{{/* The annotations of a resource. Argument: dict "root" ., with "extra" for its own ones. Empty
without any. */}}
{{- define "skills-ostendorf-cloud.annotations" -}}
{{- include "skills-ostendorf-cloud.mergeMaps" (list .root.Values.additionalAnnotations .extra) }}
{{- end }}

{{/* The name of the ServiceAccount of the pods. */}}
{{- define "skills-ostendorf-cloud.serviceAccountName" -}}
{{- if .Values.serviceAccountCreate -}}
{{- default (include "skills-ostendorf-cloud.fullname" .) .Values.serviceAccountName -}}
{{- else -}}
{{- default "default" .Values.serviceAccountName -}}
{{- end -}}
{{- end }}

{{/* The time a pod gets to stop: the drain delay plus 30 seconds. */}}
{{- define "skills-ostendorf-cloud.gracePeriodSeconds" -}}
{{- add .Values.shutdownDrainSeconds 30 -}}
{{- end }}

{{/* The image reference. A digest wins over a tag. The tag defaults to appVersion. */}}
{{- define "skills-ostendorf-cloud.image" -}}
{{- if .Values.imageDigest -}}
{{- printf "%s@%s" .Values.imageRepository .Values.imageDigest -}}
{{- else -}}
{{- printf "%s:%s" .Values.imageRepository (default .Chart.AppVersion .Values.imageTag) -}}
{{- end -}}
{{- end }}

{{/* The public address: the value, or built from host, path and TLS secret, or empty. */}}
{{- define "skills-ostendorf-cloud.publicUrl" -}}
{{- if .Values.publicUrl -}}
{{- trimSuffix "/" .Values.publicUrl -}}
{{- else if .Values.ingressHost -}}
{{- printf "%s://%s%s" (ternary "https" "http" (ne (default "" .Values.ingressTlsSecret) "")) .Values.ingressHost (trimSuffix "/" (default "" .Values.ingressPath)) -}}
{{- end -}}
{{- end }}

{{/* The path of a routing rule: the path, or / at the root of a host. */}}
{{- define "skills-ostendorf-cloud.rulePath" -}}
{{- if .Values.ingressPath -}}{{ .Values.ingressPath }}{{- else -}}/{{- end -}}
{{- end }}

{{/*
The security context of the pod. With hardeningEnabled it is fixed and a value cannot weaken it (the
schema rejects one). Without it the chart sets none and the operator's podSecurityContext applies.
*/}}
{{- define "skills-ostendorf-cloud.podSecurityContext" -}}
{{- if .Values.hardeningEnabled -}}
runAsNonRoot: true
runAsUser: 65532
runAsGroup: 65532
fsGroup: 65532
seccompProfile:
  type: RuntimeDefault
{{- else -}}
{{- with .Values.podSecurityContext }}{{ toYaml . }}{{ end -}}
{{- end -}}
{{- end }}

{{/* The security context of the container, by the same rule. */}}
{{- define "skills-ostendorf-cloud.securityContext" -}}
{{- if .Values.hardeningEnabled -}}
privileged: false
allowPrivilegeEscalation: false
readOnlyRootFilesystem: true
runAsNonRoot: true
runAsUser: 65532
runAsGroup: 65532
capabilities:
  drop: ["ALL"]
seccompProfile:
  type: RuntimeDefault
{{- else -}}
{{- with .Values.securityContext }}{{ toYaml . }}{{ end -}}
{{- end -}}
{{- end }}

{{/* The variables the chart sets itself. extraEnv may not name one of them. */}}
{{- define "skills-ostendorf-cloud.ownedEnv" -}}
STATIC_SERVER_LISTEN_ADDR STATIC_SERVER_METRICS_LISTEN_ADDR STATIC_SERVER_PUBLIC_URL STATIC_SERVER_VAR_IMPRINT_URL STATIC_SERVER_VAR_PRIVACY_URL STATIC_SERVER_BEHIND_TLS_PROXY STATIC_SERVER_LOG_LEVEL
{{- end }}

{{/* Fails when extraEnv names a variable that the chart owns, any other setting of the server
(STATIC_SERVER_ without VAR_) or GODEBUG. A value of a manifest variable (STATIC_SERVER_VAR_*) is
allowed unless the chart sets it. Argument: the list. */}}
{{- define "skills-ostendorf-cloud.checkExtraEnv" -}}
{{- $owned := splitList " " (include "skills-ostendorf-cloud.ownedEnv" .) }}
{{- range . }}
{{- if or (has .name $owned) (and (hasPrefix "STATIC_SERVER_" .name) (not (hasPrefix "STATIC_SERVER_VAR_" .name))) (eq .name "GODEBUG") }}
{{- fail (printf "extraEnv: %s is set by the chart or changes the server. Use the values of the chart instead" .name) }}
{{- end }}
{{- end }}
{{- end }}

{{/* The environment of the server container, as the items of an env list. */}}
{{- define "skills-ostendorf-cloud.containerEnv" -}}
- name: STATIC_SERVER_LISTEN_ADDR
  value: ":3000"
{{- if .Values.metricsEnabled }}
- name: STATIC_SERVER_METRICS_LISTEN_ADDR
  value: "0.0.0.0:9091"
{{- end }}
{{- with include "skills-ostendorf-cloud.publicUrl" . }}
- name: STATIC_SERVER_PUBLIC_URL
  value: {{ . | quote }}
{{- end }}
{{- /* The variables are always set, also to an empty value: an empty value removes the link that the image has by default. */}}
- name: STATIC_SERVER_VAR_IMPRINT_URL
  value: {{ .Values.imprintUrl | quote }}
- name: STATIC_SERVER_VAR_PRIVACY_URL
  value: {{ .Values.privacyUrl | quote }}
- name: STATIC_SERVER_BEHIND_TLS_PROXY
  value: {{ .Values.behindTlsProxy | quote }}
- name: STATIC_SERVER_LOG_LEVEL
  value: {{ .Values.logLevel | quote }}
{{- with .Values.extraEnv }}
{{- include "skills-ostendorf-cloud.checkExtraEnv" . }}
{{ toYaml . }}
{{- end }}
{{- end }}

{{/* The image of the test pod: repository, tag and digest. Argument: the testImage values. */}}
{{- define "skills-ostendorf-cloud.testImage" -}}
{{- if .digest -}}
{{- printf "%s:%s@%s" .repository .tag .digest -}}
{{- else -}}
{{- printf "%s:%s" .repository .tag -}}
{{- end -}}
{{- end }}
