# Rigging, Motion Capture and Character Animation Catalog

## Character rigging and motion systems

| Project | Purpose | Upstream | Intake note |
|---|---|---|---|
| UniRig | Automated rigging for 3D characters | https://github.com/VAST-AI-Research/UniRig | Verify code, checkpoint and training-data terms |
| Mixamo-compatible tools / Blender Rigify | Character rig generation and control rigs | https://github.com/blender/blender | Blender GPL; rig assets and add-ons may differ |
| MediaPipe | Face, hand and body landmark tracking | https://github.com/google-ai-edge/mediapipe | Check model bundles and license terms separately |
| MMPose | Pose estimation and human keypoint workflows | https://github.com/open-mmlab/mmpose | Check checkpoints and datasets separately |
| OpenPose | Body, face and hand keypoint detection | https://github.com/CMU-Perceptual-Computing-Lab/openpose | Verify exact license and model terms |
| SMPL-X | Parametric expressive human body model | https://github.com/vchoutas/smplx | Model assets and access terms are separate; review before commercial use |
| HY-Motion | Text-conditioned human motion generation | https://github.com/Tencent-Hunyuan/HY-Motion-1.0 | Verify model and weight license; catalogued only |
| MotionBERT | 3D human motion representation and reconstruction | https://github.com/Walter0807/MotionBERT | Check checkpoint and dataset terms |
| WHAM | Human motion recovery from video | https://github.com/yohanshin/WHAM | Verify code, pretrained model and dataset rights |
| VIBE | Video-based human body pose/shape estimation | https://github.com/mkocabas/VIBE | Verify license and pretrained assets |
| Rokoko Studio / Blender integrations | Motion capture workflow reference | https://www.rokoko.com/ | Commercial product; catalogued as integration reference, not open source |

## Animation pipeline

- Input capture: video, inertial sensors, optical markers, audio or authored keyframes.
- Detection: body/hand/face landmarks and tracking confidence.
- Reconstruction: skeleton, joint positions, root trajectory and coordinate system.
- Retargeting: map source skeleton to target rig; document bone mapping and scale.
- Cleanup: foot sliding, jitter, occlusion gaps, joint limits and contact.
- Authoring: keyframes, IK/FK, constraints, blend trees and motion layers.
- Export: FBX, BVH, glTF/GLB, USD or engine-specific format.
- Validation: skeleton hierarchy, bind pose, joint orientation, frame rate and root motion.

## Consent and identity safeguards

Use motion/face/voice recordings only with appropriate authorization. Keep identity-bearing source media access-controlled and retention-limited. Avoid using a real person's likeness or motion identity without consent. Maintain provenance for capture, retargeting, model versions and synthetic edits.
