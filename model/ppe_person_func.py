# CVAT auto-annotation function for the Bouygues Construction Site PPE Detection demo.
#
# This is a small, open stand-in model. It uses torchvision's Faster R-CNN
# (COCO weights, BSD 3-Clause) and boxes people as the `person` label, so
# `bash scripts/auto_annotate.sh` runs end to end on this machine and you can see
# boxes land in CVAT the same way your own model would. COCO has no hard hat or
# vest class, so this stand-in does not draw hard_hat or safety_vest boxes.
#
# It is NOT the hard hat and vest model from the demo. That was a Roboflow-hosted
# model; its weights are trained and hosted by Roboflow and cannot be downloaded,
# and the Roboflow integration is a CVAT Online feature. Its first-pass boxes are
# already in the restored project, so you still see what it did.
#
# To plug in your own model (for example one trained in Azure ML), read
# model/README.md. In short: load your model below, return one
# cvataa.rectangle(<label index>, [x1, y1, x2, y2]) per detection, and list your
# labels in `spec` with the names used in the CVAT project
# (hard_hat, safety_vest, person).
#
# Run it with: bash scripts/auto_annotate.sh
import PIL.Image
import torch
from torchvision.models.detection import (
    FasterRCNN_MobileNet_V3_Large_FPN_Weights,
    fasterrcnn_mobilenet_v3_large_fpn,
)

import cvat_sdk.auto_annotation as cvataa

_weights = FasterRCNN_MobileNet_V3_Large_FPN_Weights.DEFAULT
_model = fasterrcnn_mobilenet_v3_large_fpn(weights=_weights).eval()
_transforms = _weights.transforms()
_PERSON = _weights.meta["categories"].index("person")

# The label name must match a label in the CVAT project.
spec = cvataa.DetectionFunctionSpec(labels=[cvataa.label_spec("person", 0)])


def detect(context: cvataa.DetectionFunctionContext, image: PIL.Image.Image):
    threshold = 0.5 if context.conf_threshold is None else context.conf_threshold
    with torch.no_grad():
        result = _model([_transforms(image.convert("RGB"))])[0]
    return [
        cvataa.rectangle(0, [float(v) for v in box])
        for box, label, score in zip(result["boxes"], result["labels"], result["scores"])
        if int(label) == _PERSON and float(score) >= threshold
    ]
