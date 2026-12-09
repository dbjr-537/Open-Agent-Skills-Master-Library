# AI Video Editing and Compositing Catalog

## Editing and production workbenches

| Project | Role | Upstream | Intake note |
|---|---|---|---|
| Kdenlive | Nonlinear desktop video editor | https://github.com/KDE/kdenlive | GPL project; check bundled codec/plugin terms |
| Shotcut | Cross-platform video editor | https://github.com/mltframework/shotcut | GPL; dependencies and codecs have separate licenses |
| OpenShot | Nonlinear video editor | https://github.com/OpenShot/openshot-qt | GPL; review bundled assets |
| Olive | Nonlinear editor research/project | https://github.com/olive-editor/olive | Verify project maturity and current license |
| Blender | 3D, compositing, motion graphics and video sequence editor | https://github.com/blender/blender | GPL; add-ons and assets have separate terms |
| Natron | Node-based compositing | https://github.com/NatronGitHub/Natron | GPL; plugins and footage require separate review |
| FFmpeg | Media probing, transcoding, filtering and muxing | https://github.com/FFmpeg/FFmpeg | LGPL/GPL configuration depends on build options and linked libraries |
| Remotion | Programmatic video with React | https://github.com/remotion-dev/remotion | License/usage terms vary by use; review current terms |
| MoviePy | Python video editing and compositing | https://github.com/Zulko/moviepy | MIT repository listing; codec dependencies vary |
| PySceneDetect | Shot/scene boundary detection | https://github.com/Breakthrough/PySceneDetect | BSD-3-Clause repository listing |
| OpenCV | Computer vision and video processing | https://github.com/opencv/opencv | Apache-2.0; optional components may have separate terms |
| HyperFrames | HTML/CSS/GSAP to rendered video | https://github.com/backblaze-labs/hyperframes | Verify repository and dependency licenses before importing |

## AI-assisted editing functions to catalogue

- Transcript-based editing, silence removal and speaker-aware cuts.
- Scene/shot detection, highlight extraction and automatic reframing.
- Background/object removal, inpainting, relighting and localized retakes.
- Caption generation, subtitle alignment, translation and typography QA.
- B-roll search, shot matching, storyboard-to-timeline assembly.
- Color matching, stabilization, denoising, deinterlacing and restoration.
- Multitrack audio mixing, loudness normalization and sound design.
- Render queues, proxies, review links, versioning and delivery presets.

## Pipeline design

Keep source media immutable. Store edit decisions in a versioned project/timeline representation; render outputs to a separate directory. Record source clip hashes, timecodes, transforms, filters, model/checkpoint versions, fonts, LUTs, music rights, output codec and render settings. Never overwrite camera originals.

## License and safety notes

A free editor does not make its bundled codecs, plugins, templates, stock footage, fonts, music or model assets free for every use. Check each component. Obtain permission for footage and identifiable people; use human review before publishing synthetic edits.
