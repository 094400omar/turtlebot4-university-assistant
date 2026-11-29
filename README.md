# J.A.R.V.I.S. — TurtleBot 4 Campus Assistant & Smoke Detection.

J.A.R.V.I.S. is an indoor campus robot built by our graduation team at New Giza University. It patrols a mapped building, responds to spoken requests for directions, and uses an onboard camera to flag cigarettes and vapes. A security guard reviews the captured image in a Flutter app before a warning can be assigned.

## Watch the robot in action

| Demonstration | What to look for |
| --- | --- |
| [Robot hardware showcase](demos/JARVIS_Robot_Hardware_Showcase.mp4) · 1:03 | A campus walkthrough of the assembled TurtleBot 4, including its mobile base, raised frame and mounted hardware. |
| [Smoking detection demo](demos/JARVIS_Smoking_Detection_Demo.mp4) · 0:33 | A recording of the live camera display as the detection status changes during a demonstration. |

## My contribution · Omar Khalifa

I worked across most of the robot system, from configuring the physical TurtleBot 4 to developing its computer vision and contributing to the mobile application. AI/ML was my main focus.

| Area | My involvement |
| --- | --- |
| Robot configuration and integration | I worked directly on the TurtleBot 4 setup and helped bring its navigation and camera systems together for indoor patrol. |
| Computer vision | I worked on cigarette and vape detection and on pose-based violence detection. The evaluation below covers the cigarette and vape model. |
| Flutter application | I contributed to the Flutter and Firebase app that connected robot detections with the guard’s review queue and the student warning view. |

## From camera frame to reviewed case

```mermaid
flowchart TD
    A["OAK-D Lite captures a candidate"] --> B["PC rechecks the image"]
    B -->|Below threshold| C["Record false alarm"]
    B -->|Passes threshold| D["Queue image for guard review"]
    D -->|Dismiss| C
    D -->|Confirm and assign| E["Update student warning record"]
```

The onboard detector had to pick out small objects while the robot was moving. A pen or phone held in someone’s hand could resemble a cigarette or vape. We added examples of these look-alikes to training and used a second model on a PC to recheck candidate images. The app showed the evidence image, label, confidence, time and location so a guard could judge each case.

## Configuring the robot for a real building

The TurtleBot 4 patrolled predefined waypoints using ROS 2 Jazzy and Nav2. AMCL matched LiDAR observations to a saved occupancy map with a resolution of 5 cm per pixel. During testing, Nav2 sometimes aborted a goal when localization or coordinate transforms were still starting. The team added readiness checks and a fixed startup sequence before sending the first waypoint. A no-reverse configuration accounted for the prototype’s added upper structure.

## Voice assistance and mobile controls

Saying **“Hey Jarvis”** paused the patrol. The assistant listened for the request, transcribed it locally, and checked whether the requested room was reachable. For directions, it asked for confirmation before publishing a ROS 2 navigation command. It could also answer staff location and schedule queries.

The Flutter app gave guards access to pending cases, review history and robot controls. A guard could send a command through Firestore, where a process on the control PC picked it up for execution. Students could view their own confirmed warnings and look up campus information.

## Detector evaluation

Our final report compares four training runs. After correcting the class mappings and training a 50-epoch baseline, we introduced robot-camera backgrounds and hard negatives such as phones, pens and bottles.

| Validation metric | 50-epoch baseline | Final YOLO26 Nano |
| --- | ---: | ---: |
| Precision | 0.923 | 0.921 |
| Recall | 0.887 | 0.909 |
| mAP@0.50 | 0.948 | 0.955 |
| Missed cigarettes | 148 | 129 |
| Missed vapes | 112 | 87 |
| Background false positives | 458 | 447 |

The final model caught more cigarettes and vapes, with a small drop in precision. It reached **0.761 mAP@0.50–0.95** and a best **F1 of 0.91** at a confidence threshold of 0.350. These are validation results. On the moving robot, distance, lighting and viewing angle remained practical limits on small-object detection.

## Evaluation figures and integration tests

![Final precision–recall curves for cigarette and vape detection](figures/precision-recall.png)

[Explore the confusion matrix, confidence threshold analysis, robot startup checks and voice tests](docs/engineering-notes.md).

## Run the portfolio examples

These Python 3 examples were written for this case study. Both run offline with the standard library.

**Compare the team's experiments.** The [validation results CSV](results/training-runs.csv) transcribes all four runs from the final report. From the repository root, compare the 50-epoch baseline with the selected model:

```sh
python scripts/compare_runs.py --baseline 2 --candidate 4
```

The final run missed 19 fewer cigarettes and 25 fewer vapes, while precision decreased by 0.2 percentage points. Use run numbers 1 through 4 to inspect the other trade-offs.

**Try the review workflow.** This [standalone example](examples/review_demo.py) starts with a synthetic PC recheck score. The threshold below is illustrative. The example operates on one case per invocation and requires no camera, student records or cloud credentials.

```sh
python examples/review_demo.py --score 0.80 --threshold 0.70
python examples/review_demo.py --score 0.80 --threshold 0.70 --decision dismiss
python examples/review_demo.py --score 0.80 --threshold 0.70 --decision confirm
```

The first command leaves the case pending. Dismissing it adds zero warnings. Confirming and assigning it adds one. Scores below the threshold are filtered before review.

Run the [automated checks](tests/test_portfolio.py) from the repository root:

```sh
python -m unittest discover -s tests -v
```

## Project materials

This repository documents the team’s graduation project using the final report, *AI-Powered University Assistant Robot for Autonomous Patrol, Smoke Detection, and Voice Interaction*, and the final presentation. The original implementation and model weights are currently unavailable.
