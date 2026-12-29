from paddleocr import PaddleOCR
import numpy as np
import cv2

img = cv2.imread("test.jpg")
img = img[433:460, 207:347]

ocr = PaddleOCR (
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False
)

result = ocr.predict(img)
res = result[0]
print(res['rec_texts'][0])
