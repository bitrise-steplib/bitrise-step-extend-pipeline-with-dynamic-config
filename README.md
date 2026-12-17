# Extend Pipeline with Dynamic Configuration

[![Step changelog](https://shields.io/github/v/release/bitrise-steplib/bitrise-step-extend-pipeline-with-dynamic-config?include_prereleases&label=changelog&color=blueviolet)](https://github.com/bitrise-steplib/bitrise-step-extend-pipeline-with-dynamic-config/releases)

Adds the Workflows of a generated bitrise.yml to the running Pipeline.

<details>
<summary>Description</summary>

Adds Workflows to the Pipeline that is running, based on a bitrise.yml that an earlier Step of this Workflow generated.

Bitrise treats a Workflow that contains this Step as a generator Workflow. Run the generator as part of a Pipeline, generate a bitrise.yml in an earlier Step, then pass it to this Step either as a string (`content`) or as a file (`content_file_path`). Set exactly one of the two.

The Step sends the generated YAML to Bitrise, which merges the Workflows of one of its Pipelines into the running Pipeline. If the generated YAML defines a single Pipeline, that one is used. If it defines more than one, set `pipeline_name` to choose. Other Pipelines in the generated YAML are ignored.

The Step fails if Bitrise rejects the generated YAML, for example because it is invalid or the merged Pipeline would exceed a limit. The error message from Bitrise is printed in the log.
</details>

## 🧩 Get started

Add this step directly to your workflow in the [Bitrise Workflow Editor](https://docs.bitrise.io/en/bitrise-ci/workflows-and-pipelines/steps/adding-steps-to-a-workflow.html).

You can also run this step directly with [Bitrise CLI](https://github.com/bitrise-io/bitrise).

> [!NOTE]
> This Step is part of Dynamic Pipelines, which is in closed beta. It only works for workspaces enrolled in the beta, and its behavior and inputs may change before general availability.

The Step must run in a Workflow that is part of a Pipeline. Generate the bitrise.yml in an earlier Step of the same Workflow, then pass it to this Step:

```yaml
pipelines:
  dynamic:
    workflows:
      generate: {}

workflows:
  generate:
    steps:
    - git-clone@8: {}
    - script@1:
        title: Generate the bitrise.yml
        inputs:
        - content: ./scripts/generate-pipeline.sh > $BITRISE_SOURCE_DIR/generated.yml
    - extend-pipeline-with-dynamic-config@1:
        inputs:
        - content_file_path: $BITRISE_SOURCE_DIR/generated.yml
```

If the generated YAML defines more than one Pipeline, choose the one to add:

```yaml
    - extend-pipeline-with-dynamic-config@1:
        inputs:
        - content_file_path: $BITRISE_SOURCE_DIR/generated.yml
        - pipeline_name: tests
```


## ⚙️ Configuration

<details>
<summary>Inputs</summary>

| Key | Description | Flags | Default |
| --- | --- | --- | --- |
| `content` | The generated bitrise.yml as a string.  Set exactly one of `content` and `content_file_path`. |  |  |
| `content_file_path` | Path to a file that contains the generated bitrise.yml. The Step reads the file and sends its contents.  Set exactly one of `content` and `content_file_path`. |  |  |
| `pipeline_name` | Which Pipeline of the generated bitrise.yml to add to the running Pipeline.  Leave it empty if the generated YAML defines exactly one Pipeline: that one is used. Required if it defines more than one. This is not the name of the running Pipeline. |  |  |
| `app_url` | URL of the app on Bitrise. The extend request goes to this app. | required | `$BITRISE_APP_URL` |
| `build_slug` | Slug of the generator Workflow's build on Bitrise. | required | `$BITRISE_BUILD_SLUG` |
| `build_api_token` | The build's API token. Bitrise uses it to check that the request comes from this build. | required, sensitive | `$BITRISE_BUILD_API_TOKEN` |
| `is_debug` | If set to true, the Step prints debug logs. | required | `false` |
</details>

<details>
<summary>Outputs</summary>
There are no outputs defined in this step
</details>

## 🙋 Contributing

We welcome [pull requests](https://github.com/bitrise-steplib/bitrise-step-extend-pipeline-with-dynamic-config/pulls) and [issues](https://github.com/bitrise-steplib/bitrise-step-extend-pipeline-with-dynamic-config/issues) against this repository.

For pull requests, work on your changes in a forked repository and use the Bitrise CLI to [run step tests locally](https://docs.bitrise.io/en/bitrise-ci/bitrise-cli/running-your-first-local-build-with-the-cli.html).

Learn more about developing steps:

- [Create your own step](https://docs.bitrise.io/en/bitrise-ci/workflows-and-pipelines/developing-your-own-bitrise-step/developing-a-new-step.html)
