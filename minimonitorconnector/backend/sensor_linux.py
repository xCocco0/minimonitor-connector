"""
@file sensor_linux.py

@brief Read sensor data from Linux

Copyright 2026 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

import subprocess
import json
import re

import logging
logger = logging.getLogger(__name__)


class SensorSet(object):

    class Scanner():
        def __init__(self):
            self.sample = self.update()
            self.__available_sensors = list(self.sample.keys())
        def available_sensors(self):
            return self.__available_sensors
        def update(self):
            return {}
        def supported(self):
            return len(self.__available_sensors) > 0

    class RadeonTopScanner(Scanner):
        def __init__(self):
            super().__init__()

        def update(self):
            self.sample = self.__run_radeontop()
            return self.sample

        def __run_radeontop(self):
            try:
                r = subprocess.run(["radeontop","-d","-","-l","1","-t","100"], capture_output=True)
                lines = r.stdout.decode().split("\n")
            except Exception as e:
                logger.error("Could not parse readeontop output: %s", str(e))
                return {}

            if r.returncode != 0:
                return {}

            sens = dict()

            def __parse_line(line):
                try:
                    content = line.split(":", 1)[1]
                    for entry in content.split(","):
                        args = entry.strip().split(" ")
                        key = args[0]
                        for i, sval in enumerate(args[1:]):
                            match = re.fullmatch(r"(\d+(\.\d+)?)([^\d].*)?", sval)
                            val = float(match[1])
                            unit = match[3]
                            if unit == "ghz":
                                val *= 1000
                            dkey = "radeongpu.%s" % key
                            if len(args) > 2:
                                dkey += str(i+1)
                            sens[dkey] = val
                except Exception as e:
                    logger.error("Could not parse radeontop output: %s", str(e))
        
            __parse_line(lines[1])
            
            return sens

    class TopScanner(Scanner):
        def __init__(self):
            super().__init__()

        def update(self):
            self.sample = self.__run_top()
            return self.sample

        def __run_top(self):

            try:
                r = subprocess.run(["top","-b","-n","1","-E","m","-p","1"], capture_output=True)
                output = r.stdout.decode()
            except Exception as e:
                logger.error("Could not parse top output: %s", str(e))
                return {}
            
            if r.returncode != 0:
                return {}
            
            sens = dict()

            prefix = "system"

            cpu_line = re.search(r"%Cpu\(s\):(.+)", output)
            if cpu_line:
                cpu_map = {"us": "user", "sy": "system", "ni": "nice", "id": "idle",
                           "wa": "iowait", "hi": "hardint", "si": "softint", "st": "steal"}
                matches = re.findall(r"(\d+,\d+|\d+)\s+([a-z]+)", cpu_line.group(1))
                for val, label in matches:
                    key = cpu_map.get(label, label)
                    sens[f"{prefix}.cpu_usage.{key}"] = float(val.replace(",", "."))

            if f"{prefix}.cpu_usage.idle" in sens:
                sens[f"{prefix}.cpu_usage.all"] = 100 - sens[f"{prefix}.cpu_usage.idle"]

            mem_line = re.search(r"MiB Mem\s*:(.+)", output)
            if mem_line:
                matches = re.findall(r"(\d+,\d+|\d+)\s+([\w/]+)", mem_line.group(1))
                for val, label in matches:
                    key = label.replace("/", "_").lower()
                    sens[f"{prefix}.memory_mib.{key}"] = float(val.replace(",", "."))
                    sens[f"{prefix}.memory_gib.{key}"] = sens[f"{prefix}.memory_mib.{key}"]/1000

            swap_line = re.search(r"MiB Swap:\s*(.+)", output)
            if swap_line:
                matches = re.findall(r"(\d+,\d+|\d+)\s+([\w\s]+?)(?:,|$)", swap_line.group(1))
                for val, label in matches:
                    label = label.strip().lower().replace(" ", "_")
                    num_val = float(val.replace(",", "."))

                    if "avail" in label:
                        sens[f"{prefix}.memory_mib.available"] = num_val
                        sens[f"{prefix}.memory_gib.available"] = sens[f"{prefix}.memory_mib.available"]/1000
                    else:
                        sens[f"{prefix}.swap_mib.{label}"] = num_val
                        sens[f"{prefix}.swap_gib.{label}"] = sens[f"{prefix}.swap_mib.{label}"]/1000


            return sens

    class LMSensorsScanner(Scanner):
        def __init__(self):
            super().__init__()

        def update(self):
            self.sample = self.__run_lm_sensors()
            return self.sample

        def __run_lm_sensors(self):

            try:
                r = subprocess.run(["sensors","-j"], capture_output=True)
                data = json.loads(r.stdout.decode())
            except Exception as e:
                logger.error("Could not parse sensors output: %s", str(e))
                return dict()

            if r.returncode != 0:
                return {}
            
            sens = dict()

            def __append_to(key, val, d):
                try:
                    v = float(val)
                    v = max(0, val)
                except ValueError:
                    # reject strings and weird stuff
                    return

                fkey = key.replace(" ","").replace("+","")
                d[fkey] = v

            def __parse_children_recursive(jsubdict, key_arr, outdict):
                for k, i in jsubdict.items():
                    key_arr_next = key_arr + [k]
                    if type(i) is dict:
                        __parse_children_recursive(i, key_arr_next, outdict)
                    else:
                        __append_to(".".join(key_arr_next), i, outdict)

            __parse_children_recursive(data, [], sens)

            return sens

    class NvidiaSmiScanner(Scanner):
        def __init__(self):
            super().__init__()
            if self.supported:
                logger.warning("nvidia-smi integration is untested. Expect several bugs.")

        def update(self):
            self.sample = self.__run_nvidia_smi()
            return self.sample

        def __run_nvidia_smi(self):
            prefix = "nvidiagpu"
            query_keys = [
                "memory.total",
                "memory.reserved",
                "memory.used",
                "memory.free",
                "utilization.gpu",
                "utilization.memory",
                "encoder.stats.averageFps",
                "encoder.stats.averageLatency",
                "temperature.gpu",
                "temperature.memory",
                "power.draw",
                "fan.speed",
            ]
            try:
                r = subprocess.run(["nvidia-smi","--query-gpu",
                        ",".join(query_keys),
                        "--format=csv,noheader,nounits"], capture_output=True)
                line = r.stdout.decode()
            except Exception as e:
                logger.error("Could not parse nvidia-smi output: %s", str(e))
                return {}
            if r.returncode != 0:
                return {}
            
            sens = {}

            for key, sval in zip(query_keys,line.split(", ")):
                try:
                    sens[f"{prefix}.{key}"] = float(sval)
                except (ValueError, TypeError):
                    pass

            return sens

    def __init__(self):
        self.sample = dict()
        self.sensors = list()
        self.supported_scanners = list()
        self.enabled_scanners = set()

        for scanner in [self.RadeonTopScanner(), self.TopScanner(), self.LMSensorsScanner(), self.NvidiaSmiScanner()]:
            if scanner.supported():
                self.supported_scanners.append(scanner)

    def available_sensors_hw(self):
        for scanner in self.supported_scanners:
            for name in scanner.available_sensors():
                yield name, scanner

    def available_sensors(self):
        for name, scanner in self.available_sensors_hw():
            yield name

    def set_sensors(self, list_of_keys):
        self.sensors.clear()
        self.enabled_scanners.clear()
        for scanner in self.supported_scanners:
            for sensorname in scanner.available_sensors():
                if sensorname in list_of_keys:
                    self.sensors.append(sensorname)
                    self.enabled_scanners.add(scanner)
        self.sample = {k: 0.0 for k in self.sensors}

    def active_sensors(self):
        return list(self.sensors.keys())

    def update(self):
        for scanner in self.enabled_scanners:
            scanner.update()
            for key, value in scanner.sample.items():
                if key in self.sensors:
                    self.sample[key] = value
        return self.sample

    def get(self, key):
        if key in self.sample.keys():
            return float(max(0, self.sample[key]))
        return None

if __name__ == "__main__":
    ss = SensorSet()
    sensorlist = ss.available_sensors()
    ss.set_sensors(sensorlist)
    sample = ss.update()
    for name, value in sample.items():
        print("%-50s: %-20s " % (name, value))
