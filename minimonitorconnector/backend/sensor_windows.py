"""
@file sensor_windows.py

@brief Read sensor data from Windows

Copyright 2026 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from HardwareMonitor.Hardware import Computer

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

    def sensor_to_key(self, sensor):
        return str(sensor.Name).replace(" ","").replace("+","").replace(".","") + "." + str(sensor.SensorType)
    
    def available_sensors_hw(self):
        for hardware in self.__computer.Hardware:
            for subhardware  in hardware.SubHardware:
                for sensor in subhardware.Sensors:
                    yield self.sensor_to_key(sensor), sensor, subhardware
            for sensor in hardware.Sensors:
                yield self.sensor_to_key(sensor), sensor, hardware

    def available_sensors(self):
        for name, s, hw in self.available_sensors_hw():
            yield name

    def active_sensors(self):
        for key in self.__sensors.keys():
            yield self.sensor_to_key(self.__sensors[key]), self.__sensors[key]

    def set_sensors(self, list_of_keys):
        for sensor_key, sensor, hw in self.available_sensors_hw():
            if sensor_key in list_of_keys:
                self.__sensors[sensor_key] = sensor
                self.__hw.add(hw)
        
    def update(self):
        for h in self.__hw:
            h.Update()
        for k in self.__sensors.keys():
            self.sample[k] = self.__sensors[k].Value
        return self.sample
    
    def get(self, key):
        # this is to handle special casts/conversions
        # currently, we just replace negative values with 0
        if key in self.sample.keys():
            return float(max(0, self.sample[key]))
        return None

if __name__ == "__main__":

    sensorset = SensorSet()
    for k, s, hw in sensorset.available_sensors_hw():
        hw.Update()
        a = f"Sensor: {s.Name},"
        b = f"type: {s.SensorType},"
        c = f"value: {s.Value}"
    print("%40s: %-40s %-20s " % (k,a,b), type(s.Value), s.Value)




