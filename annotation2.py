import cv2
img = cv2.imread("image.jpg")
h, w = img.shape[:2]
y = h - 50
cv2.arrowedLine(img, (20, y), (w - 20, y), (0, 0, 255), 3, tipLength=0.02)
cv2.arrowedLine(img, (w - 20, y), (20, y), (0, 0, 255), 3, tipLength=0.02)
text = f"Width: {w} pixels"
text_size = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 1, 2)[0]
x = (w - text_size[0]) // 2
cv2.putText(img, text, (x, y - 15),cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
cv2.imshow("Annotated Image Width", img)
cv2.imwrite("annotated_width.jpg", img)
cv2.waitKey(0)
cv2.destroyAllWindows()