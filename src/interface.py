#!/usr/bin/env python3

from ppadb.client import Client


def init_connection():
    adb = Client(host='127.0.0.1', port=5037)
    devices = adb.devices()


    if (len(devices) == 0):
        print("Couldn't find any device")
        exit(1)

    return devices[0]












if __name__=="__main__":
    device = init_connection()
    device.shell('input touchscreen tap 600 900')