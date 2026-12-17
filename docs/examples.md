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
