# RealSense depth checks for object detections

A hardware-free bench demo for checking depth at a detection center before logging
its 3D position. It exercises the actual
[RealSense SDK deprojection function](https://github.com/realsenseai/librealsense/wiki/Projection-in-RealSense-SDK-2.0)
with synthetic depth images and known camera intrinsics.

## Run on Windows

Tested with Python 3.14 and the pinned Windows x64 SDK wheel.

```powershell
py -3.14 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python depth_check.py
.venv/Scripts/python -m unittest -v
```

The flat sample produces roughly (0.008, 0, 0.8) meters in the depth camera
coordinate frame. The sample with holes fails the minimum of 18 valid pixels
in a 5×5 patch. The foreground/background boundary fails the 50-mm depth-spread
check. Rejected samples report a reason and omit the point.

For recorded frames, convert raw samples to millimeters using the recording's
depth scale, and use the matching depth intrinsics. The detection center must
be in that same image space. Map detections into it first if they originate
from a separate RGB stream. Thresholds are illustrative and need evaluation
on representative recordings. The demo runs offline and only reports diagnostics.
