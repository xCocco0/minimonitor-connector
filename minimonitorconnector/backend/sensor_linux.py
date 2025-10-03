"""
@file sensor_linux.py

@brief Read sensor data from Linux

Copyright 2025 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

import subprocess
import json
import re

import logging
logger = logging.getLogger(__name__)

class SensorSet(object):

    def __init__(self):
        self.sample = dict()
        self.has_top = self.__check_program("top")
        self.has_radeontop = self.__check_program("radeontop")
        self.has_nvidia_smi = self.__check_program("nvidia_smi")
        self.has_lm_sensors = self.__check_program("sensors")

    def update(self):

        ### cpu_load, dram_free, dram_used from top ###

        if self.has_top:
            self.__run_top()
        else:
            self.sample["cpu_load"] = 0
            self.sample["dram_used"] = 0
            self.sample["dram_free"] = 0

        ### gpu_load from radeontop ###

        if self.has_radeontop:
            self.__run_radeontop()
            # don't know how to track fps with AMD ###
            self.sample["fps"] = -1
        elif self.has_nvidia_smi:
            self.__run_nvidia_smi()
        else:
            logger.warn("Neither radeontop or nvidia-smi are installed. GPU information will be limited")
            self.sample["gpu_load"] = 0
            self.sample["gpu_mem_used"] = 0
            self.sample["gpu_mem_total"] = 0
            self.sample["fps"] = -1
        
        ### cpu_temp, gpu_temp from sensors ###

        if self.has_lm_sensors:
            self.__run_lm_sensors()
        else:
            self.sample["cpu_temp"] = 0
            self.sample["gpu_temp"] = 0

        return self.sample

    ### internal methods ###

    def __check_program(self, program):
        sb = subprocess.run(["sh","-c","command -v %s" % program], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return sb.returncode == 0

    def __run_top(self):

        try:
            r = subprocess.run(["top","-b","-n","1","-E","m","-p","1"], capture_output=True)
            lines = r.stdout.decode().split("\n")
        except Exception as e:
            logger.error("Could not parse top output: %s", str(e))
            self.sample["cpu_load"] = 0
            self.sample["dram_used"] = 0
            self.sample["dram_free"] = 0
            return
        
        try:
            tmp = re.search(r"([0-9]+,[0-9]) id", lines[2])
            cpu_load = 100 - float(tmp.groups()[0].replace(",","."))
        except Exception as e:
            logger.error("Could not parse cpu_load: %s", str(e))
            cpu_load = 0
            
        try:
            tmp = re.search(r"([0-9]+,[0-9]) total", lines[3])
            dram_total = float(tmp.groups()[0].replace(",","."))
        except Exception as e:
            logger.error("Could not parse dram_total: %s", str(e))
            dram_total = 0

        try:
            tmp = re.search(r"([0-9]+,[0-9]) free", lines[3])
            dram_free = float(tmp.groups()[0].replace(",","."))
        except Exception as e:
            logger.error("Could not parse dram_free: %s", str(e))
            dram_free = 0
            
        # we also count buffer/cache in used dram
        dram_used = dram_total - dram_free

        self.sample["cpu_load"] = cpu_load
        self.sample["dram_used"] = dram_used/1024
        self.sample["dram_free"] = dram_free/1024

    def __run_radeontop(self):
        
        try:
            r = subprocess.run(["radeontop","-d","-","-l","1","-t","100"], capture_output=True)
            lines = r.stdout.decode().split("\n")
        except Exception as e:
            logger.error("Could not parse readeontop output: %s", str(e))
            self.sample["gpu_load"] = 0
            self.sample["gpu_mem_used"] = 0
            self.sample["gpu_mem_total"] = 0
            return

        try:
            tmp = re.search(r"gpu ([0-9]+.[0-9]+)%", lines[1])
            gpu_load = float(tmp.groups()[0])
        except Exception as e:
            logger.error("Could not parse gpu_load: %s", str(e))
            gpu_load = 0

        try:
            tmp = re.search(r"vram ([0-9]+.[0-9]+)% ([0-9]+.[0-9]+)mb", lines[1])
            gpu_mem_used_perc = float(tmp.groups()[0])
            gpu_mem_used = float(tmp.groups()[1])
            gpu_mem_total = gpu_mem_used/(gpu_mem_used_perc/100)
        except Exception as e:
            logger.error("Could not parse gpu_mem: %s", str(e))
            gpu_mem_used_perc = 0
            gpu_mem_used = 0
            gpu_mem_total = 0

        self.sample["gpu_load"] = gpu_load
        self.sample["gpu_mem_used"] = gpu_mem_used/1024
        self.sample["gpu_mem_total"] = gpu_mem_total/1024

    def __run_nvidia_smi(self):
        #nvidia-smi --query-gpu utilization.gpu,encoder.stats.averageFps --format=csv,noheader,nounits
        logger.warn("nvidia-smi integration is untested. Expect several bugs.")
        try:
            r = subprocess.run(["nvidia-smi","--query-gpu",
                    "utilization.gpu,encoder.stats.averageFps",
                    "--format=csv,noheader,nounits"], capture_output=True)
            line = r.stdout.decode()
        except Exception as e:
            logger.error("Could not parse nvidia-smi output: %s", str(e))
            self.sample["gpu_load"] = 0
            self.sample["fps"] = 0
            return
        
        tmp = line.split(",")
        gpu_load = float(tmp[0].strip())
        fps = float(tmp[1].strip())

        self.sample["gpu_load"] = gpu_load
        self.sample["fps"] = fps

    def __run_lm_sensors(self):

        try:
            r = subprocess.run(["sensors","-j"], capture_output=True)
            data = json.loads(r.stdout.decode())
        except Exception as e:
            logger.error("Could not parse sensors output: %s", str(e))
            self.sample["cpu_temp"] = 0
            self.sample["gpu_temp"] = 0
            return

        gpu_temp = 0
        cpu_temp = 0
        for k1 in data.keys():
            if re.match(r".*gpu.*", k1):
                # gpu
                gpu_temp = data[k1]["edge"]["temp1_input"]
            elif re.match(r".*coretemp.*", k1):
                # cpu
                proc = 0
                while f"Core {proc}" in data[k1]:
                    cpusens = data[k1][f"Core {proc}"]
                    for k3 in cpusens.keys():
                        if k3[-5:] == "input":
                            cpu_temp = max(cpusens[k3], cpu_temp)
                    proc += 1

        self.sample["cpu_temp"] = cpu_temp
        self.sample["gpu_temp"] = gpu_temp



if __name__ == "__main__":
    ss = SensorSet()
    ss.update()
    for k in ss.sample.keys():
        print(k, ss.sample[k])
