#!/usr/bin/env python3


import os
import matplotlib.image as mpimg
import matplotlib.pyplot as plt
import numpy as np
from math import floor


from screenshot import Screenshot


class NumberRecognizer:

    _ref_images = None

    def __init__(self):
        numbers_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../ressources/numbers/')
        ref_files = len(os.listdir(numbers_dir))
        self._ref_images = []
        for file in range(ref_files) :
            filename = os.path.join(numbers_dir, f"{file+1}.png")
            self.init_one_ref_image(filename)


    def init_one_ref_image(self, filename):
        image = mpimg.imread(filename)
        image = np.array(image[2:-2,2:-2,0]) # we also cut borders
        image = Screenshot.purify(image)
        image = NumberRecognizer.cut_arround_number(image)
        image = NumberRecognizer.inflate(image)
        self._ref_images.append(image)

    def recognize_this_number(self, test_image):
        test_image = Screenshot.purify(test_image[2:-2, 2:-2]) # we remove borders and grey pixels
        test_image = NumberRecognizer.cut_arround_number(test_image)
        test_image = NumberRecognizer.inflate(test_image)
        (index, min_distance) = (0, np.sum((test_image-np.ones([len(test_image),len(test_image[0])]))**2))
        for i, ref_image in enumerate(self._ref_images):
            distance = NumberRecognizer.compute_distance(test_image, ref_image)
            if distance < min_distance:
                (index, min_distance) = (i+1, distance)
        return(index)

    @staticmethod
    def cut_arround_number(image):
        len_x = len(image[0])
        len_y = len(image)
        top = 0
        bot = len_y-1
        left = 0
        right = len_x-1
        while np.sum(image[top,:]) == len_x:
            top += 1
            if top == len_y: # case of all white image
                return image
        while np.sum(image[bot,:]) == len_x:
            bot -= 1
        while np.sum(image[:,left]) == len_y:
            left += 1
        while np.sum(image[:,right]) == len_y:
            right -= 1
        return np.array(image[top:bot, left:right])

    def compute_distance(test_image, ref_image, max_offset=1):
        min_distance = len(test_image) * len(test_image[0])
        for offset_x in range(-max_offset,max_offset):
            for offset_y in range(-max_offset,max_offset):
                image_difference = test_image[offset_y+max_offset:offset_y-max_offset,offset_x+max_offset:offset_x-max_offset] \
                                  - ref_image[max_offset         :-max_offset        ,max_offset         :-max_offset]
                new_distance = np.sum((image_difference)**2)
                min_distance = min(min_distance, new_distance)
        return min_distance

    @staticmethod
    def inflate(image, new_x_size = 60, new_y_size = 60):
        new_image = np.zeros([new_y_size+1,new_x_size+1]) # Easier to manage if we can out_of_range
        y_max = len(image)
        x_max = len(image[0])
        coeff_aire = new_x_size*new_y_size
        for J in range(y_max):
            j1 = floor(J*new_y_size/y_max)
            j2 = floor((J+1)*new_y_size/y_max)
            for I in range(x_max):
                i1 = floor(I*new_x_size/x_max)
                i2 = floor((I+1)*new_x_size/x_max)
                # corners :
                new_image[j1,i1] += ((i1+1)/new_x_size  -I /x_max) * ((j1+1)/new_y_size  -J /y_max) * image[J,I] * coeff_aire
                new_image[j1,i2] += ((I +1)/x_max-i2/new_x_size)   * ((j1+1)/new_y_size  -J /y_max) * image[J,I] * coeff_aire
                new_image[j2,i1] += ((i1+1)/new_x_size  -I /x_max) * ((J +1)/y_max-j2/new_y_size)   * image[J,I] * coeff_aire
                new_image[j2,i2] += ((I +1)/x_max-i2/new_x_size)   * ((J +1)/y_max-j2/new_y_size)   * image[J,I] * coeff_aire
                # edges :
                for i in range(i1+1, i2):
                    new_image[j1,i] += ((j1+1)/new_y_size  -J /y_max) * image[J,I] * new_y_size
                    new_image[j2,i] += ((J +1)/y_max-j2/new_y_size)   * image[J,I] * new_y_size
                for j in range(j1+1, j2):
                    new_image[j,i1] += ((i1+1)/new_x_size  -I /x_max) * image[J,I] * new_x_size
                    new_image[j,i2] += ((I +1)/x_max-i2/new_x_size)   * image[J,I] * new_x_size
                # center :
                for i in range(i1+1,i2):
                    for j in range(j1+1,j2):
                        new_image[j,i] = image[J,I]
        return new_image[:-1,:-1]



def test_inflate():
    a = np.ones([5,5])

    for i in range(5,12):
        b = NumberRecognizer.inflate(a,i)
        print(i,'\n',b,np.sum(b)*25/(i*i),'\n')


    a = np.zeros([5,5])
    a[0,0] = 1.
    b = NumberRecognizer.inflate(a,6)
    print('\n',b,np.sum(b)*25/36,'\n')

    a = np.zeros([5,5])
    a[0,1] = 1.
    b = NumberRecognizer.inflate(a,6)
    print('\n',b,np.sum(b)*25/36,'\n')

    a = np.zeros([5,5])
    a[1,1] = 1.
    b = NumberRecognizer.inflate(a,6)
    print('\n',b,np.sum(b)*25/36,'\n')

    a = np.zeros([5,5])
    a[2,2] = 1.
    b = NumberRecognizer.inflate(a,6)
    print('\n',b,np.sum(b)*25/36,'\n')

    a = np.zeros([5,5])
    a[1,2] = 1.
    a[2,1] = 1.
    a[1,1] = 1.
    a[2,2] = 1.
    b = NumberRecognizer.inflate(a,6)
    print('\n',b,np.sum(b)*25/36,'\n')

    a = np.zeros([5,5])
    a[1,2] = 1.
    a[2,2] = 1.
    b = NumberRecognizer.inflate(a,6)
    print('\n',b,np.sum(b)*25/36,'\n')

    a = np.zeros([5,5])
    a[1,2] = 1.
    a[2,1] = 1.
    a[1,1] = 1.
    a[2,2] = 1.
    a[2,3] = 1.
    a[3,2] = 1.
    a[3,3] = 1.
    b = NumberRecognizer.inflate(a,6)
    print('\n',b,np.sum(b)*25/36,'\n')


    a = np.zeros([3,3])
    a[1,1] = 1.
    b = NumberRecognizer.inflate(a,5)
    print('\n',b,np.sum(b)*9/25,'\n')
    


if __name__=="__main__":
    test_inflate()