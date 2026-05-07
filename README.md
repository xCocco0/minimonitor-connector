
# MiniMonitor Connector

This is a simple Python Qt application that reads and sends data to an ESP32 [MiniMonitor](https://github.com/xCocco0/esp-minimonitor). 

**Features**:
- collect data from hardware sensors and pushes the data to a connected device (supports both serial and HTTP)
- customize meter bar appearance
- configure device (set environment variables amd wifi credentials) without connecting to serial interface
- integrated `esptool.py` for flashing new images to device

## Quick install

Only for Windows, you can download the msi installer or a zip archive with the compiled
project from the releases page, without worrying about dependencies.

If you want to run automatically the application at startup, you can run `schedule_at_startup.bat`
from the installation folder.

## Requirements

Python modules required:

```sh
pip install pyside6
pip install requests
pip install pyserial
pip install esptool
```

### Windows

Also requires **HardwareMonitor** python module for reading sensors:

```sh
pip install HardwareMonitor
```

### Linux

Since HardwareMonitor is not available on Linux, the program reads data from external programs:

- **lm-sensors** for reading CPU/GPU temperatures:
  ```sh
  sudo apt install lm-sensors
  ```

- **radeontop** for AMD GPUs:
  ```sh
  sudo apt install radeontop
  ```

- **nvidia-smi** for NVIDIA GPUs*:
  ```sh
  sudo apt install nvidia-smi
  ```

<sub>*Support for NVIDIA is only experimental, as I didn't have an NVIDIA GPU for testing.

## Usage

Before starting choose either serial or HTTP mode.

Serial mode requires the full path to the device to connect to (e.g. /dev/ttyACMx on Linux or COMx on Windows), while HTTP mode requires a target address (e.g. 192.168.1.x or http://minimonitor). Either will persist when the application is closed, so there is no need to repeat this step.

To start sending data press the `start` button, to stop press `stop`. If you close the application while it is still running, the next time it is launched it will restore the previous configuration and start automatically without pressing any button. This comes particularly handy when the application is executed at start-up.

- **Choose a connection mode** – *Serial* or *HTTP* – before launching the app.  

  - **Serial mode**: supply the full device path (e.g., `/dev/ttyACMx` on Linux or `COMx` on Windows).  

  - **HTTP mode**: supply a target address (e.g., `192.168.1.x` or `http://minimonitor`).  

  Both selections persist after the application closes, so you don’t need to re‑configure each time.

- Press `Start` to begin sending data, and `Stop` to halt transmission.  

  If you close the application while it is still running, the next launch will restore the previous configuration and resume automatically. This comes particularly handy when launching at start-up.

### Menu bar functions

- **Reboot**: triggers a software reboot.

- **SNTP Sync**: manually triggers an SNTP time synchronisation.

- **Set WiFi configuration**: prompts for an SSID and password to be sent to the ESP for WiFi configuration.

- **Set hostname**: sets a new hostname to advertize through mDNS.

- **Flash new image**: flashes the chosen binary image to the device with ESP's `esptool.py`.

- **Settings**: adjust the app-related configuration, such as the update period and the serial configuration.

## Customize meter bar

You can customize the meter configuration in the `Sensor configuration` tab.

The settings will be stored locally and send to the device every time the `Start` button is pressed.

It is possible to import/export the settings as JSON file. You can find some ready-to-use
examples in [utils/](utils) directory.