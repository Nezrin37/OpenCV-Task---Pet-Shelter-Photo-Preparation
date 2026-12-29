import cv2 as cv

img = cv.imread('cat.jpg', 0)

#Question 6:
blur1 = cv.GaussianBlur(img, (3,3), 0)
cv.imshow('Blurred Image', blur1)
cv.waitKey(0)
cv.destroyAllWindows()
cv.imwrite("blur_3.jpg", blur1)


blur2 = cv.GaussianBlur(img, (9,9), 0)
cv.imshow('Blurred Image', blur2)
cv.waitKey(0)
cv.destroyAllWindows()
cv.imwrite("blur_9.jpg", blur2)


blur3 = cv.GaussianBlur(img, (21,21), 0)
cv.imshow('Blurred Image', blur3)
cv.waitKey(0)
cv.destroyAllWindows()
cv.imwrite("blur_21.jpg", blur3)


#As the kernel size increases, the image becomes more blurred and fine details become less visible. 
# The (3,3) kernel produces a slight blur, while (21,21) produces a much stronger blur.

#Question 7: (100, 200) and (200, 300
edges1 = cv.Canny(img, 50, 100)
cv.imshow("Edge 1", edges1)
cv.waitKey(0)
cv.destroyAllWindows()
cv.imwrite("canny_edges1.jpg", edges1)


edges2 = cv.Canny(img, 100, 200)
cv.imshow("Edge 2", edges2)
cv.waitKey(0)
cv.destroyAllWindows()
cv.imwrite("canny_edges2.jpg", edges2)


edges3 = cv.Canny(img, 200, 300)
cv.imshow("Edge 3", edges3)
cv.waitKey(0)
cv.destroyAllWindows()
cv.imwrite("canny_edges3.jpg", edges3)


#When the threshold values increase, fewer edges are detected because the detection becomes stricter. 
#Lower thresholds detect more details, while higher thresholds mainly detect stronger edges.

#Question 8:
og_canny = cv.Canny(img, 50, 100)
cv.imshow('Orginal', og_canny)
cv.waitKey(0)
cv.destroyAllWindows()

blur_canny = cv.Canny(blur3, 50, 100)
cv.imshow('Blurred', blur_canny)
cv.waitKey(0)
cv.destroyAllWindows()

#The original image shows more detailed edges, while the blurred image shows fewer edges. 
#Blurring helps remove small details and noise, resulting in cleaner and less detailed edge detection.