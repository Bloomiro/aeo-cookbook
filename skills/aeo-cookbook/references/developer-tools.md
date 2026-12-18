# Check whether a developer can finish the task

Use this for an explicit developer tool review or a relevant part of a [full audit](full-audit.md). For a narrow docs question, check only the requested step.

Choose one concrete outcome, such as verifying a webhook signature locally. Record the runtime, package version, operating system and expected result. Distinguish three questions.

| Question | Evidence |
|---|---|
| Would an assistant suggest this tool? | An observed answer to the task without the product name |
| Can a newcomer follow the instructions? | The official quickstart, package registry and prerequisites for the same release |
| Does the suggested code work? | A reproducible check or a documented mismatch with that release |

Start with the official domain and verify the package owner before following install instructions. Compare the package name, import, method, parameters, authentication and expected output against the versioned API reference and release notes. Trace the first mismatch. A renamed method in an older supported release may still be correct.

Inspect examples as text first. Only with permission, run reviewed commands in an isolated disposable environment using synthetic inputs. Avoid real credentials, production endpoints, billable calls and unreviewed install hooks. If execution is unavailable, label the check **documentation only**. Never report a successful install based on reading a page.

For a webhook example, use a local test secret and a fixed payload. A valid signature should pass and a changed payload should fail. If the quickstart parses JSON before verification but the SDK requires raw bytes, show the exact conflicting lines. Suggest the smallest correction and repeat both cases. If the docs are current and only the assistant used a retired method, record the answer error separately.

Report the first failing step, version, evidence, expected and actual behavior, suggested owner and retest. Keep setup failures separate from recommendation counts.
