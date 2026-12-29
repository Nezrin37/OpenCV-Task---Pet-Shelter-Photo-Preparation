import cv2 as cv

img = cv.imread('cat.jpg')

#Question 4:
#Resizing image to 100x100
resize1 = cv.resize(img, (100,100))
cv.imshow('100x100', resize1)
cv.waitKey(0)
cv.imwrite("resized_100.jpg", resize1)

#Resizing image to 300x300
resize2 = cv.resize(img, (300,300))
cv.imshow('300x300', resize2)
cv.waitKey(0)
cv.imwrite("resized_300.jpg", resize2)

#Resizing image to 600x600
resize3 = cv.resize(img, (600,600))
cv.imshow('600x600', resize3)
cv.waitKey(0)
cv.destroyAllWindows()
cv.imwrite("resized_600.jpg", resize3)

#The 100 × 100 image loses more details, while the 600 × 600 image looks larger and retains more details. 
#I would choose 300 × 300 for a model because it gives a good balance between image quality and processing time.

#Question 5:
resize =  cv.resize(img, (500,100))
cv.imshow('500x100', resize)
cv.waitKey(0)
cv.destroyAllWindows()

#The image looks stretched and compressed because its original aspect ratio is not maintained during resizing. 
#This changes the appearance of the subject and can affect the quality of images used for machine learning.
