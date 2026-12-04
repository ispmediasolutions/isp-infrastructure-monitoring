
#!/usr/bin/env python3
"""
ISP Media Solutions
Server Health Monitor
Version: 1.0
"""

import os
import platform
import shutil
import socket
import time
from datetime import datetime


def get_cpu_load():
    try:
        if hasattr(os, "getloadavg"):
            return os.getloadavg()
        return None
    except OSError:
        return None


def get_memory():
    try:
        with open("/proc/meminfo", "r", encoding="utf-8") as file:
            data = {}
            for line in file:
                key, value = line.split(":", 1)
                data[key] = int(value.strip().split()[0])

        total = data["MemTotal"]
        available = data["MemAvailable"]

        used = total - available
        return total, used, available
    except (OSError, KeyError, ValueError):
        return None


def get_disk():
    return shutil.disk_usage("/")


def main():
    hostname = socket.gethostname()
    system = platform.system()
    version = platform.release()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("=" * 55)
    print(" ISP MEDIA SOLUTIONS - SERVER HEALTH MONITOR")
    print("=" * 55)

    print(f"Fecha:       {now}")
    print(f"Servidor:    {hostname}")
    print(f"Sistema:     {system} {version}")

    print("\nCPU LOAD")
    cpu = get_cpu_load()
    if cpu:
        print(f"1 minuto:    {cpu[0]:.2f}")
        print(f"5 minutos:   {cpu[1]:.2f}")
        print(f"15 minutos:  {cpu[2]:.2f}")
    else:
        print("No disponible")

    print("\nMEMORIA RAM")
    memory = get_memory()
    if memory:
        total, used, available = memory
        gb = 1024 * 1024
        print(f"Total:       {total / gb:.2f} GB")
        print(f"Utilizada:   {used / gb:.2f} GB")
        print(f"Disponible:  {available / gb:.2f} GB")
    else:
        print("No disponible")

    print("\nALMACENAMIENTO")
    disk = get_disk()
    print(f"Total:       {disk.total / (1024**3):.2f} GB")
    print(f"Utilizado:   {disk.used / (1024**3):.2f} GB")
    print(f"Libre:       {disk.free / (1024**3):.2f} GB")
    print(f"Uso:         {disk.used / disk.total * 100:.1f}%")

    print("\nESTADO")
    print("Monitor ejecutado correctamente.")
    print("=" * 55)


if __name__ == "__main__":
    main()
