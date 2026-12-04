# Walkthrough: Bouygues Construction demo on open-source CVAT

A self-guided tour of the same flow you saw in the demo, on your own machine. Open `clickthrough.html` next to this file to see each screen as it looked in CVAT Online.

Each step is marked **Free** (works in open-source CVAT) or **CVAT Online** (a paid feature, shown in the click-through only). Run `bash start.sh` first (or `bash scripts/setup.sh` and `bash scripts/restore.sh`); the links below are printed by `restore.sh` and saved in `demo/local-urls.txt`.

## a. Connects to your architecture

1. **Attach cloud storage** (Free). You asked to see CVAT against your kind of storage, Azure Blob. Here Azure Blob Storage is one of the providers: you attach a container with read access, and CVAT reads the photos in place, so nothing gets copied into a new system. Tasks are then created straight from that container.
   - Try it: open Cloud Storages in the top bar and click the plus button to see the form.
2. **Projects** (Free). Each use case gets its own project. Site PPE detection is one. If you later add another site check, that is a new project with its own labels and rules.
3. **Bouygues Construction project** (Free). Everything for PPE detection lives here: the labels, the site photos and the quality rules. Data and labels go in and out from the Actions menu, so CVAT sits between your Azure storage and your Azure ML training without changing either.
   - Try it: open the `project` link from `demo/local-urls.txt`.
4. **Project actions** (Free). Import brings in any labels you already have, so earlier work is not lost. Export sends finished labels out in the format your Azure ML training expects.
5. **Export formats** (Free). These are standard formats such as COCO and YOLO. For Azure ML, the labels go out as a COCO export that you copy into your Azure ML workspace storage, and your training picks them up from there. Your engineers can run the same export from the API, the Python SDK or the command line.
   - Try it: Actions, Export dataset, then open the format list.

## b. Project setup

6. **Labels set once** (Free). Here is the job written as labels: hard_hat, safety_vest and person as boxes, plus person_mask for the SAM-assisted mask you asked to see. You set them once here and every batch of site photos inherits them, so every annotator and every model works to the same definitions.
7. **Label details** (Free). Each label can carry extra detail. hard_hat has no attributes yet. If your sites need more, such as a hat colour, adding it later is one edit, and every batch picks it up.
   - Try it: click the pencil on the hard_hat label, look, then Cancel.
8. **The batches** (Free). Site photos come in as batches, called tasks. Each one inherits the labels we just saw. With an Azure container attached, a batch like this is created straight from the container. Here is one batch, ready to work on.

## c. Automatic annotation

9. **A batch of 15 images** (Free). There are 15 construction-site photos here, split into jobs of 10, so several people can work at the same time. On your photos the batch size is whatever your sites produce.
10. **Task actions** (Free). You asked to see a custom model pre-label a batch. Before anyone draws a box, a model takes the first pass over every photo in the task. People then fix what it got wrong instead of starting from a blank image.
11. **Choose a model** (CVAT Online). First we choose which model takes the first pass on the batch.
   - On open source: the dialog only lists models deployed with Nuclio, a separate setup. Run `bash scripts/auto_annotate.sh` instead; it runs a model on your machine and uploads its boxes to the "run the model" task.
12. **Models you can use** (CVAT Online). Every model connected to the account is listed here. For this demo it is a hard hat and vest model. Your own Azure ML models would show up here the same way, once your engineers wrap them as a CVAT AI agent.
   - On open source: the Models page here only lists models deployed with Nuclio; hosted models and AI agents are CVAT Online. Your own model plugs in through `cvat-cli` or the Python SDK with a function file; `model/README.md` shows how.
13. **Automatic annotation** (CVAT Online). Pick a model and map what it knows to your labels. Here the construction safety model's helmet class maps to your hard_hat label, and vest and person map the same way. One click and every photo in the batch gets a first pass. Your own model plugs in exactly like this.
   - On open source: this dialog needs models deployed with Nuclio, a separate setup. The simpler route is `scripts/auto_annotate.sh`, which runs a model on your machine and uploads its boxes.
14. **The jobs the model labeled** (Free). Here are the jobs. The model has drafted every photo in both of them. Let's open one and see what it did.
15. **Model pre-labels** (Free). This is a carpentry team on a scaffolded deck. The model has already drawn the hard hats, vests and people. Where it falls short is exactly what a person fixes, so the effort goes into the hard cases, like small or half-hidden hard hats.
   - Try it: open the `model_job` link. Press F and D to move between images.
16. **AI tools** (CVAT Online). With Segment Anything 3 you type what you are looking for in plain words. Here, person, to outline the workers for the person_mask label.
   - On open source: Segment Anything 3 text prompts are not included. You can draw a person_mask by hand with the brush tool in the left bar. See the SAM 3 screen in `clickthrough.html`.
17. **Every person found** (CVAT Online). One word, and every worker in the photo is outlined as a mask, in seconds instead of tracing by hand. No training and no setup. An annotator still checks each one and keeps what is right, which matters on a site full of scaffolding and hi-vis barriers that look like vests.
   - On open source: not included. See this screen in `clickthrough.html`.

## d. Human in the loop

18. **Filter by who made it** (Free). People fix what the model got wrong. A reviewer can show only what the model drew, or only what a person drew, and correct from there. Every label keeps track of who made it, so you always know what a person checked.
   - Try it: in the job, click Filters, Add rule, pick Source.
19. **Back to the batch** (Free). The next question is who does the labeling and who signs off.
20. **Add annotators** (CVAT Online). Each job has an assignee and a stage, so roles decide who labels and who reviews before anything is accepted. If you need more hands, Outsource Labeling sends the batch to CVAT's annotators, who work to the same labels and the same quality rules alongside your people.
   - On open source: job assignees, stages and reviewer roles work here; open a job's row in the task to set them. Outsource Labeling to CVAT's annotators is a CVAT Online service and is not included.

---

The photos are a public dataset, not your data: "construction safety" dataset from the Roboflow 100 benchmark (roboflow-100/construction-safety-gsnvb, version 2) on Roboflow Universe, https://universe.roboflow.com/roboflow-100/construction-safety-gsnvb, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: 15 of the 209 valid and test images selected (kept as site_000 to site_142), classes helmet and vest renamed hard_hat and safety_vest, no-helmet and no-vest boxes left out, converted to CVAT format. Details in `LICENSES.md`.

