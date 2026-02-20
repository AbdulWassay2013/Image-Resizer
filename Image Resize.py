import cv2
image = cv2.imread("images.jpg")
gray_image = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
resize_image = cv2.resize(gray_image,(224,224))
cv2.imshow("proccessed image",resize_image)
key = cv2.waitKey(0)
if key == ord("s"):
    cv2.imwrite("images.jpg",resize_image)
    print("Gray Image Saved")
else:
    print("Image Not Saved")
cv2.destroyAllWindows()