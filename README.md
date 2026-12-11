# duatic_dynaarm

[![Jazzy](https://github.com/Duatic/duatic_dynaarm/raw/badges/jazzy.svg)](https://github.com/Duatic/duatic_dynaarm/actions?query=branch%3Amain)
[![Kilted](https://github.com/Duatic/duatic_dynaarm/raw/badges/kilted.svg)](https://github.com/Duatic/duatic_dynaarm/actions?query=branch%3Amain)
[![Lyrical](https://github.com/Duatic/duatic_dynaarm/raw/badges/lyrical.svg)](https://github.com/Duatic/duatic_dynaarm/actions?query=branch%3Amain)
[![Rolling](https://github.com/Duatic/duatic_dynaarm/raw/badges/rolling.svg)](https://github.com/Duatic/duatic_dynaarm/actions?query=branch%3Amain)

This repository contains the [ros2_control](https://control.ros.org/) based driver for the [Duatic DynaArm](https://www.duatic.com/dynaarm), the necessary description package and a simple demo application

# Citation

If you use this software in your research, please cite it as:

```bibtex
@misc{duatic_dynaarm,
  author       = {{Duatic AG}},
  title        = {duatic\_dynaarm: ros2\_control driver and description for the {Duatic DynaArm}},
  year         = {2026},
  howpublished = {\url{https://github.com/Duatic/duatic_dynaarm}},
  note         = {Product page: \url{https://www.duatic.com/dynaarm}. Accessed: YYYY-MM-DD}
}
```

# License

The contents are licensed under the BSD-3-Clause  [license](LICENSE).\
Images in this repository are to be licensed separately if you want to use them for any other usecase than forking this repository. Please open an issue in order to get in touch with us.
3D models may only be used for the sole purpose of operating a robotics stack. It is explicitly not allowed to use them for reproduction of any parts.

# Dependencies

All dependencies with their corresponding version are listed in the [repos.list](./repos.list).

| Name | Description | License
| ---  | --- | --- |
| [ecat_sdk_master](https://github.com/Duatic/ecat_sdk_master) | Object oriented wrapper around the soem_interface | BSD-3-Clause |
| [rsl_drive_sdk](https://github.com/leggedrobotics/rsl_drive_sdk) | Basic drive sdk for the DynaDrives | BSD-3-Clause |
| [soem_interface](https://github.com/Duatic/soem_interface) | Ethercat wrapper library around SOME | GPL v3 |
| [duatic_message_logger](https://github.com/Duatic/duatic_message_logger) | Logging library which allows logging with and without ROS | BSD-3-Clause |

# Usage

Please note this repository uses [git-lfs](https://git-lfs.com/) to store large files such as 3d models. See the [official git-lfs instructions](https://git-lfs.com/) on how to use it.

Some simple example can be found in the [dynaarm_demo](./duatic_dynaarm_demo) package.
For more detailed information please refer to the DynaArm [documentation](https://docs.duatic.com)


# Contributing

Please see the [Contributing guide](./CONTRIBUTING.md)

---

EtherCAT® is a registered trademark and patented technology, licensed by Beckhoff Automation GmbH, Germany.
