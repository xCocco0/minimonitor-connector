"""
@file sensor_windows.py

@brief Read sensor data from Windows

Copyright 2025 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from HardwareMonitor.Hardware import Computer, SensorType

relevant_sensors = [
        {"var": "cpu_load",      "type": SensorType.Load,        "sensorname": "CPU Total"        },
        {"var": "cpu_temp",      "type": SensorType.Temperature, "sensorname": "Core Max"         },
        {"var": "dram_used",     "type": SensorType.Data,        "sensorname": "Memory Used"      },
        {"var": "dram_free",     "type": SensorType.Data,        "sensorname": "Memory Available" },
        {"var": "gpu_load",      "type": SensorType.Load,        "sensorname": "GPU Core"         },
        {"var": "gpu_temp",      "type": SensorType.Temperature, "sensorname": "GPU Core"         },
        #{"var": "gpu_mem_used",  "type": SensorType.SmallData,   "sensorname": "GPU Memory Used"  },
        #{"var": "gpu_mem_total", "type": SensorType.SmallData,   "sensorname": "GPU Memory Total" },
        {"var": "fps",           "type": SensorType.Factor,      "sensorname": "Fullscreen FPS"   },
]

class SensorSet(object):

    def __init__(self):
        self.__hw = set()
        self.__sensors = dict()
        self.sample = dict()

        self.__computer = Computer()
        self.__computer.IsMotherboardEnabled = False
        self.__computer.IsControllerEnabled = False
        self.__computer.IsCpuEnabled = True
        self.__computer.IsGpuEnabled = True
        self.__computer.IsBatteryEnabled = False
        self.__computer.IsMemoryEnabled = True
        self.__computer.IsNetworkEnabled = False
        self.__computer.IsStorageEnabled = False

        self.__computer.Open()
        #self.__computer.Accept(UpdateVisitor())

        def __checkSensor(s, h):
            #print(f"\t\tSensor: {s.Name}, type: {s.SensorType}, value: {s.Value}")
            for sd in relevant_sensors:
                if s.SensorType == sd["type"] and s.Name == sd["sensorname"]:
                    self.__sensors[sd["var"]] = s
                    self.__hw.add(h)
                    return

        for hardware in self.__computer.Hardware:
            for subhardware  in hardware.SubHardware:
                for sensor in subhardware.Sensors:
                    __checkSensor(sensor, subhardware)
            for sensor in hardware.Sensors:
                __checkSensor(sensor, hardware)

        
    def update(self):
        for h in self.__hw:
            h.Update()
        for k in self.__sensors.keys():
            self.sample[k] = self.__sensors[k].Value
        return self.sample




