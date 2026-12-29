import cv2 as cv
import numpy as np
import matplotlib

# print(cv.__version__)
# print(np.__version__)
# print(matplotlib.__version__)

#Question 1:
#Load the image
img = cv.imread("cat.jpg")
print(img.shape)
# print(img.dtype)
# print(img)

grayscale = cv.imread('cat.jpg', 0)
print(grayscale.shape)
# print(grayscale)
cv.imwrite("grayscale.jpg", grayscale)
 
#A colour image contains three channels: Blue, Green and Red (BGR).
# A grayscale image contains only one channel  that represents the brightness of each pixel.

#Question 2:
print(img[100,150])
print(grayscale[100,150])

#Question 3:
#If OpenCV couldn't find or read cat.jpg, then cv.imread() returns none. 
#So trying to take the shape of image will return an error as None doesn't have .shape attribute.

if img is None:
    print("Image not found")
else:
    print('Image has been loaded successfully')