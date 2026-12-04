# The model, and how to plug in your own

## What is here

`ppe_person_func.py` is a small open stand-in detector. It runs on your own machine
through `cvat-cli` and uploads `person` boxes to CVAT, so you can see exactly how a
model plugs in. It uses torchvision's Faster R-CNN (COCO weights, BSD 3-Clause). The
weights download on first run (about 75 MB), and torchvision brings PyTorch (about
300 MB). No weights ship in this package, and no images leave your machine.

COCO has no hard hat or vest class, so the stand-in only boxes people. That is
expected: it is here to show the plumbing, not to match the demo model.

```bash
bash scripts/auto_annotate.sh            # runs on the 10-photo "run the model" task (starts empty)
bash scripts/auto_annotate.sh --main     # runs on the 15-photo live task instead, replacing its first-pass boxes
bash scripts/auto_annotate.sh --keep     # keeps existing boxes and adds to them (expect doubles)
```

The answer key is never touched. Restoring into a fresh CVAT brings the original
project back.

## This is not the hard hat and vest model from the demo

The first-pass boxes in the restored project were made in CVAT Online by a
Roboflow-hosted model (construction safety, Roboflow 100). Its weights are trained
and hosted by Roboflow and cannot be downloaded, and the Roboflow integration is a
CVAT Online feature, so that model is not included and cannot be re-run here. Its
boxes carry over in the backup, so you still see its first pass and can score it with
`bash scripts/quality_report.sh`.

## Plugging in your own model (open source)

Open-source CVAT runs your model through `cvat-cli` or the Python SDK. Your model
runs wherever you run the command; CVAT only receives the boxes.

1. **Edit the function file.** In `ppe_person_func.py`, load your own model instead
   of torchvision, and list the labels it returns, using the project's label names:

   ```python
   spec = cvataa.DetectionFunctionSpec(labels=[
       cvataa.label_spec("hard_hat", 0),
       cvataa.label_spec("safety_vest", 1),
       cvataa.label_spec("person", 2),
   ])

   def detect(context, image):
       # run your model on the PIL image, then return one box per detection
       return [cvataa.rectangle(label_index, [x1, y1, x2, y2]) for ...]
   ```

   Your model can be loaded from a file on disk (for example a PyTorch or ONNX model
   exported from Azure ML), or `detect()` can call a model you already serve over
   HTTPS (for example an Azure ML online endpoint) with your own key, read from an
   environment variable. Never write a key into the file.

2. **Run it.** `bash scripts/auto_annotate.sh` calls
   `cvat-cli task auto-annotate <task id> --function-file model/ppe_person_func.py`.
   Add your model's Python packages to `model/requirements.txt` first.

3. **Or call it from your own pipeline** with the Python SDK:

   ```python
   from cvat_sdk import make_client
   import cvat_sdk.auto_annotation as cvataa
   import ppe_person_func as fn

   with make_client("http://localhost:8080", credentials=("demo", "<password>")) as client:
       cvataa.annotate_task(client, TASK_ID, fn, clear_existing=True)
   ```

SDK auto-annotation docs: https://docs.cvat.ai/docs/api_sdk/sdk/auto-annotation/

## What is CVAT Online or Enterprise only

- Picking a model from the Automatic annotation dialog with one click, with models
  registered on the Models page (Roboflow, Hugging Face) or connected as an AI agent
  (`cvat-cli function create-native` and `run-agent`).
- In open-source CVAT the Automatic annotation dialog only lists models deployed with
  Nuclio, which is a separate server setup. The command-line route above is the
  simpler way to evaluate.

## License

torchvision is BSD 3-Clause, and the COCO weights are downloaded from torchvision.
The stand-in is for evaluation only; it does not know hard hats or vests. See
`LICENSES.md` for the dataset and model credit.
