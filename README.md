# TurtleBot 4 University Assistant

A New Giza University graduation project combining autonomous indoor patrol, cigarette and vape detection, and voice assistance. During patrol, the robot captured images of possible smoking-related objects. A second model checked each candidate before a security guard reviewed the evidence in a mobile app.

## My contribution

I’m Omar Khalifa. My main contribution was AI/ML work on smoking-related object detection and violence detection. I also helped configure the TurtleBot itself. The results below cover the cigarette and vape detector evaluated in our final report.

## Detecting small objects during patrol

Cigarettes and vapes occupy a small part of a robot-camera image. A phone or pen held in someone’s hand can also trigger a detection. Across four training runs, our team corrected class mappings, extended training, added robot-camera backgrounds, and introduced hard negatives such as phones, pens and bottles.

The OAK-D Lite camera ran the first detection stage on its onboard processor. A PC rechecked candidate images. Cases that passed the confidence threshold entered the Flutter app through Firebase. A guard could dismiss a false alarm or confirm an incident after inspecting the image.

| Reported evaluation metric | Final YOLO26 model |
| --- | ---: |
| Precision | 0.921 |
| Recall | 0.909 |
| mAP at IoU 0.50 | 0.955 |
| mAP averaged over IoU 0.50–0.95 | 0.761 |

Compared with the 50-epoch baseline, the selected model missed fewer vape objects (112 down to 87) and produced fewer background false positives (458 down to 447). Precision moved from 0.923 to 0.921 as recall rose from 0.887 to 0.909. These figures come from the team's model evaluation. They measure object detection, not whether a person committed a violation.

## How the robot worked

- **Patrol:** ROS 2 Jazzy and Nav2 guided the TurtleBot 4 between waypoints. AMCL used LiDAR observations to localize the robot on a saved indoor map.
- **Voice assistance:** A wake phrase paused patrol so the robot could listen. For navigation requests, the assistant checked the destination and asked for confirmation before sending a movement command.
- **Mobile review:** The Flutter and Firebase application gave guards a queue of candidate images and showed students their confirmed warnings.

## Project materials

This case study draws on the team's final report, *AI-Powered University Assistant Robot for Autonomous Patrol, Smoke Detection, and Voice Interaction*, and graduation presentation. The original source code and trained weights are currently unavailable.
