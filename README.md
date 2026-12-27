![Version](https://img.shields.io/badge/version-0.7.0-blue)
![Status](https://img.shields.io/badge/status-stable-green)
![License](https://img.shields.io/badge/license-MIT-green)

# Rig Core

<table width="600"><tr>
<td width="150"><img src="preview.svg"></td>
<td>Shared core library for <a href="https://github.com/rokubop/talon-mouse-rig">talon-mouse-rig</a> and <a href="https://github.com/rokubop/talon-gamepad-rig">talon-gamepad-rig</a>. Provides base classes, lifecycle, layer groups, mode operations, and animation infrastructure.</td>
</tr></table>

This repo does nothing by itself - it's meant to be used as a dependency by other rigs.

Rigs built on it can be called from any thread. `BaseRigState` holds one lock over the frame tick and every entry point, and runs callbacks after letting go.

Timers run on Talon's cron. To run them on a clock of your own, override `user.rig_core_scheduler`.

## Installation

Clone this repo into your [Talon](https://talonvoice.com/) user directory:

```sh
# Mac/Linux
cd ~/.talon/user

# Windows
cd ~/AppData/Roaming/talon/user

git clone https://github.com/rokubop/talon-rig-core
```

## More Talon packages
Check out my other Talon packages for UI, mouse control, input mapping, and more at [talon-hub-roku](https://github.com/rokubop/talon-hub-roku).
