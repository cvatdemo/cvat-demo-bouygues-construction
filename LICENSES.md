# Licenses and credit

## Photos and labels

"construction safety" dataset from the Roboflow 100 benchmark (roboflow-100/construction-safety-gsnvb, version 2) on Roboflow Universe, https://universe.roboflow.com/roboflow-100/construction-safety-gsnvb, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: 15 of the 209 valid and test images selected (kept as site_000 to site_142), classes helmet and vest renamed hard_hat and safety_vest, no-helmet and no-vest boxes left out, converted to CVAT format.

- Source: construction safety (Roboflow 100 benchmark, roboflow-100/construction-safety-gsnvb, version 2), held-out valid and test splits only (https://universe.roboflow.com/roboflow-100/construction-safety-gsnvb/dataset/2)
- License: CC BY 4.0
- Changes made for this demo: 15 of the 209 validation and test images selected (kept as site_000 to site_142); classes helmet and vest renamed hard_hat and safety_vest; no-helmet and no-vest boxes left out; converted to CVAT format.

- Real photos of people at work in hard hats and hi-vis: building sites, rail track work, groundworks, concrete pours and scaffolding. Mostly web and stock photography, not fixed site cameras.
- Some frames carry stock-photo watermarks or captions. The dataset is licensed CC BY 4.0 as stated by Roboflow; the images were collected from the web by the dataset author, so use them only to try CVAT and do not reuse individual frames elsewhere.
- Labels are hard_hat, safety_vest and person as boxes, plus person_mask as a mask. The answer key covers all 15 photos (41 hard hats, 41 safety vests, 41 people).
- person_mask has no answer-key examples (the dataset has no masks), so masks you draw are not scored.
- None of the 15 photos are from the training split of the model that made the first-pass boxes.

## Model

- The first-pass boxes come from the construction safety model on Roboflow Universe
  (roboflow-100/construction-safety-gsnvb, Roboflow 100 benchmark), the same CC BY 4.0 project as the
  photos. It is hosted by Roboflow and is not included here.
- `model/ppe_person_func.py` uses torchvision's Faster R-CNN MobileNetV3 detector with COCO weights.
  torchvision is BSD 3-Clause licensed. It is downloaded only if you run `scripts/auto_annotate.sh`.
  It boxes people only; it has no hard hat or vest class.
- The first-pass boxes in the backup were made in CVAT Online by a Roboflow-hosted model, construction safety (Roboflow 100, https://universe.roboflow.com/roboflow-100/construction-safety-gsnvb/model/1). Its weights are trained and hosted by Roboflow; they are not included here and cannot be downloaded. Roboflow integration is a CVAT Online feature, so this model cannot be re-run in open-source CVAT. Its boxes carry over in the backup, so you still see its first pass. `model/ppe_person_func.py` is a small open stand-in so `scripts/auto_annotate.sh` runs end to end, and `model/README.md` shows how your own model plugs in through cvat-cli or the Python SDK.

## CVAT

CVAT is open source under the MIT License: https://github.com/cvat-ai/cvat. `scripts/setup.sh`
downloads it at tag `v2.82.0`. CVAT Online features shown in `clickthrough.html` are not part
of the open-source release.
