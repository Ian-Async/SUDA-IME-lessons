import cv2
import numpy as np
from PIL import Image, ImageEnhance

def geometric_transform(image):
    resized_image = cv2.resize(image, None, fx=0.5, fy=0.5)
    return resized_image

def enhance_image(image):
    enhancer = ImageEnhance.Contrast(image)
    enhanced_image = enhancer.enhance(1.5)
    return enhanced_image

def adjust_face(image):
    face_cascade = cv2.CascadeClassifier("/Library/Frameworks/Python.framework/Versions/3.9/lib/python3.9/site-packages/cv2/data/haarcascade_frontalface_default.xml")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    if len(faces) > 0:
        for (x, y, w, h) in faces:
            face_image = image[y:y+h, x:x+w]
            enhanced_face_image = enhance_image(Image.fromarray(cv2.cvtColor(face_image, cv2.COLOR_BGR2RGB)))
            image[y:y+h, x:x+w] = cv2.cvtColor(np.array(enhanced_face_image), cv2.COLOR_RGB2BGR)
    return image

input_image_path = "/Users/caoyiyang/Desktop/2129409047曹一洋/1-处理前.jpg"
output_image_path = "/Users/caoyiyang/Desktop/2129409047曹一洋/1-处理后.jpg"

input_image = cv2.imread(input_image_path)

processed_image = input_image.copy()
processed_image = geometric_transform(processed_image)
processed_image = Image.fromarray(cv2.cvtColor(processed_image, cv2.COLOR_BGR2RGB))  # 转换成 PIL 图像对象

processed_image = adjust_face(np.array(processed_image))  # 将 PIL 图像对象转换回 OpenCV 格式的数组

cv2.imwrite(output_image_path, processed_image)
print("处理后的图像已保存到:", output_image_path)