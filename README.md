
# MiniMonitor Connector

This is a simple Python Qt application that reads and sends data to an ESP32 [MiniMonitor](https://github.com/xCocco0/esp-minimonitor). 

## Requirements

Python modules required:

```sh
pip install pyside6
pip install requests
pip install pyserial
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

- **Reboot** - restarts the ESP device.  

- **SNTP Sync** - manually triggers an SNTP time synchronisation.  

- **Set Wi‑Fi configuration** - prompts for an SSID and password to be sent to the ESP for WiFi configuration.

- **Settings** - adjust the app-related configuration, such as the update period and the serial configuration.




