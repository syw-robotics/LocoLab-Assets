# LocoLab robot assets

Source models for [LocoLab](https://github.com/syw-robotics/LocoLab). Each directory under `unitree/` contains one robot with the relative paths expected by its URDF or MJCF. The initial models come from LocoLab commit `c72ca26685e7ad98efede606fa18e19e0a2f4f61`. The original license files are preserved.

Training users can fetch one robot with `python -m locolab.assets.robots fetch go2` in their LocoLab environment. Supported names are `as2`, `b2`, `g1`, `go2` and `go2w`.

To publish a version, commit the source changes, run `python pack.py OUTPUT_DIRECTORY`, and attach the resulting archives to a new tagged release. Pin the release and printed SHA-256 digests in LocoLab.
