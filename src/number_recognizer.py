#!/usr/bin/env python3


import os
import matplotlib.image as mpimg
import numpy as np


from screenshot import Screenshot


class NumberRecognizer:

    _ref_images = None

    def __init__(self):
        numbers_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../ressources/numbers/')
        ref_files = len(os.listdir(numbers_dir))
        self._ref_images = []
        for file in range(ref_files) :
            image = mpimg.imread(os.path.join(numbers_dir, f"{file+1}.png"))
            self._ref_images.append(np.array(image[:,:,0]))

    def recognize_this_number(self, test_image):
        test_image = Screenshot.purify(test_image[2:-2, 2:-2]) # we remove borders and grey pixels
        test_image = NumberRecognizer.inflate(test_image)
        (index, min_distance) = (0, np.sum((test_image-np.ones([len(test_image),len(test_image[0])]))**2))
        for i, ref_image in enumerate(self._ref_images):
            distance = NumberRecognizer.compute_distance(test_image, ref_image)
            if distance < min_distance:
                (index, min_distance) = (i+1, distance)
        return(index)
        
    def compute_distance(test_image, ref_image):
        min_distance = len(test_image) * len(test_image[0])
        for offset_x in range(-3,3):
            for offset_y in range(-3,3):
                new_distance = np.sum((test_image[offset_y+3:offset_y-3,offset_x+3:offset_x-3]-ref_image[5:-5,5:-5])**2)
                min_distance = min(min_distance, new_distance)
        return min_distance

    @staticmethod
    def inflate(image):
        return image
