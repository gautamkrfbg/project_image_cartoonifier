import cv2
import numpy as np
from tkinter import Tk, filedialog

def cartoonify_image(img):
    img = cv2.resize(img, (600, 600))

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.medianBlur(gray, 5)

    edges = cv2.adaptiveThreshold(
        blur, 255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY,
        9, 9
    )

    color = cv2.bilateralFilter(img, 9, 300, 300)
    cartoon = cv2.bitwise_and(color, color, mask=edges)

    return img, cartoon


root = Tk()
root.withdraw()


file_path = filedialog.askopenfilename(
    title="Select an Image",
    filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")]
)

if file_path:
    img = cv2.imread(file_path)

    if img is None:
        print("Error loading image!")
    else:
        original, cartoon = cartoonify_image(img)

        cv2.imshow("Original Image", original)
        cv2.imshow("Cartoon Image", cartoon)

        cv2.waitKey(0)
        cv2.destroyAllWindows()
else:
    print("No file selected.")