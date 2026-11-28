# Engineering notes

## Vision dataset and evaluation

The final report records 12,975 training images and 3,244 validation images. Some images contain multiple objects. Background-only images teach the detector when to return an empty result.

| Split | Cigarette labels | Vape labels | Background-only images |
| --- | ---: | ---: | ---: |
| Training | 6,683 | 9,037 | 1,071 |
| Validation | 1,661 | 2,171 | 268 |

### Where the detector made mistakes

![Final detector confusion matrix with predicted classes in rows and true classes in columns](../figures/confusion-matrix.png)

Reading down the cigarette column, 1,530 cigarettes were correctly detected, two were labeled as vapes and 129 were missed. The background column shows 289 false cigarette detections and 158 false vape detections. This helps explain why the team added phone and pen examples during training and retained a second review stage during patrol.

![Precision–recall curves for cigarettes and vapes](../figures/precision-recall.png)

At an IoU threshold of 0.50, the area under the precision–recall curve was 0.940 for cigarettes and 0.970 for vapes. In robot-camera tests, viewing distance and angle made small objects difficult to resolve. Before sending a candidate to the PC, the robot checked that it persisted across frames and rejected implausibly large bounding boxes.

![F1 score against confidence threshold for both classes](../figures/f1-confidence.png)

On validation data, the combined F1 peaked at 0.91 at confidence 0.350. This curve describes the detector evaluation. The deployed system also used PC rechecking and human review.

## Bringing the physical robot online

| Stage | Readiness check | Why it mattered in testing |
| --- | --- | --- |
| Base and sensors | Clear stale nodes, load the saved map, restart the base and check odometry and LiDAR topics. | Duplicate processes or missing sensor data could leave the next stage without usable input. |
| Localization | Set the initial pose, wait for AMCL pose messages and check transforms from the map through odometry and the base to the LiDAR. | Sending a waypoint before localization settled could cause Nav2 to abort the goal. |
| Patrol | Start Nav2 with the no-reverse configuration, then start the waypoint script. | The motion configuration accounted for the upper structure carrying the camera, microphone and speaker. |
| Interaction and vision | Start the voice assistant, PC recheck and OAK camera detector. | These components consume patrol and camera events while the robot operates. |

## Voice and app integration tests

Six students tried the voice assistant in three environments using a laptop microphone and a Jabra Speak 510. The team observed typical responses about **3–5 seconds after a command ended**. Whisper handled many English commands spoken with an Egyptian accent, with occasional transcription errors.

| Scenario | Behavior documented in the project |
| --- | --- |
| A student says “Hey Jarvis” during patrol. | The assistant publishes a Boolean on `/patrol_stop` and listens while the robot is stationary. |
| A student asks for a reachable destination. | After confirmation, the assistant publishes to `/patrol_start` and sends the room name on `/voice_target_room`. Unsupported destinations are rejected before a navigation target is sent. |
| A guard dismisses an image in the Flutter app. | Firestore records the reviewed false alarm. The student's warning count stays the same. |
| A guard confirms an incident. | The guard assigns the case to a student and the confirmed warning appears in that student's view. |

The figures are from slide 33 of the team's final graduation presentation. Dataset counts, startup checks and functional test observations are from the final project report.
