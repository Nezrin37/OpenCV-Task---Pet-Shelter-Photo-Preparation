import cv2 as cv
import numpy as np

#Question 9:

black = np.zeros((200,200), dtype=np.uint8)
cv.imshow("Black Image", black)
cv.waitKey(0)
cv.destroyAllWindows()

white = 255 * np.ones((200,200), dtype=np.uint8)
cv.imshow("White Image", white)
cv.waitKey(0) 
cv.destroyAllWindows()

#Question 10:
id = np.eye(200, dtype=np.uint8)

diagonal = id*255

cv.imshow('diagonal-line image', diagonal)
cv.waitKey(0)

canny = cv.Canny(diagonal, 50, 100)
cv.imshow('Canny on diagonal  image', canny)
cv.waitKey(0)
cv.destroyAllWindows()

#Saving the image 
cv.imwrite("black_image.jpg", black)
cv.imwrite("white_image.jpg", white)
cv.imwrite("diagonal_edges.jpg", diagonal)
