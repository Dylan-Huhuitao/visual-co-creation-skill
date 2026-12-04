# Model and Environment Adaptation

Read before compiling for a new backend, when its assumptions change, or when recurring output problems suggest a mismatch.

## Identify before asking

Inspect available project records, selected model/tool configuration and execution payloads. Record only consequential information; use unknown or not exposed for unavailable fields.

| Field | Record |
| --- | --- |
| Identity | Model/provider and version; quantization/encoder where relevant |
| Components | LoRA or other adapters, version, verified trigger and settings |
| Route | Host/engine; text-to-image, image edit or another supported operation |
| Inputs | Actual source/reference assets and their roles |
| Text path | Raw submission, translation, prompt expansion or other preprocessing |
| Controls | Supported prompt channels, syntax and effective parameters |
| Evidence | Source URL/file, date, recommendation vs mechanism vs local observation |
| State | Current baseline, uncertainties, review triggers and relevant local examples |

Do not fill the profile with guessed context limits or unsupported parameters. A quantized release does not by itself imply a different prompt grammar.

If model identity materially affects the requested prompt and cannot be discovered, ask one focused question. Still advance portable composition/design work. If the user requests a direct draft, deliver it with a brief backend-unknown note rather than blocking on a questionnaire.

## Research the actual route

Consult official model cards, inference/interface docs and prompt guides first; then the component author's examples and statements. Use community results with traceable inputs as supplementary observations. Check which model/version and input path a source actually describes.

For each applicable finding record:
- Claim and whether it is a mechanism, recommendation or empirical observation.
- Source, date, relevant environment and uncertainty.
- Consequence for the current draft.

Distinguish an API that expands a short request from a local pipeline that encodes the supplied text directly. Check editing support, reference handling, prompt transformation, weight syntax, language advice and negative-conditioning mechanism separately. A prose exclusion and a dedicated negative prompt channel are different things.

Do not infer training-set language from a handful of author examples. Do not turn preferred author lengths into a proven optimum. Preserve successful counterexamples when testing language or length hypotheses.

## Reuse and refresh

Read the current profile on project re-entry. Reuse verified stable evidence; do not browse again for every sentence or ask the user to restate configuration.

Recheck affected claims after a model/version/component change, provider/local switch, altered preprocessing, task-route change, significant update or repeated failure. Review quantization or encoder changes for relevant effects rather than assuming every setting requires new grammar.

Honor explicit research requests. If access fails, record the failure and unknown claim; use a reliable dated cache when relevant or a portable draft. Never fabricate a source or guarantee model-specific compliance.

## Compact project baseline template

```text
Environment ID / last reviewed:
Model and relevant components:
Task, input roles and text-processing path:
Verified syntax / supported controls:
Current writing approach and why:
Sources with dates and claim types:
Local observations and counterexamples:
Unknowns / superseded claims:
Refresh triggers:
Actual project archive paths:
```

Keep actual model facts and user assets in the project archive. The general Skill supplies the process; it is not an evergreen catalog of model settings.
