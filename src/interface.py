#!/usr/bin/env python3

from ppadb.client import Client
from PIL import Image

class Interface:

    device = None

    def __init__(self):
        adb = Client(host='127.0.0.1', port=5037)
        devices = adb.devices()
        if (len(devices) == 0):
            print("Couldn't find any device")
            exit(1)
        self.device = devices[0]

    def save_screenshot(self):
        image = self.device.screencap()
        with open ("/home/jeremy/Jeux/Picross/Mon_automate_en_python/src/screen.png",'wb') as f:
            f.write(image)

    def touch_screen_on_these_points(self, x, y):
        for i in x:
            for j in y:
                self.device.shell(f'touchscreen tap {x} {y}')
