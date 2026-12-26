import cv2
import numpy as np
import os
from tensorflow.keras.models import Sequential  # type: ignore
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense  # type: ignore

IMG_SIZE = 64

data = []
labels = []

for label, category in enumerate(["Closed", "Open"]):
    path = "dataset/train/" + category + "/" + category   # ✅ FIXED

    for img in os.listdir(path):
        img_path = os.path.join(path, img)

        img_arr = cv2.imread(img_path)
        if img_arr is None:
            continue
        img_arr = cv2.resize(img_arr, (IMG_SIZE, IMG_SIZE))

        data.append(img_arr)
        labels.append(label)

X = np.array(data) / 255.0
y = np.array(labels)

model = Sequential([
    Conv2D(32, (3,3), activation='relu', input_shape=(64,64,3)),
    MaxPooling2D(2,2),

    Conv2D(64, (3,3), activation='relu'),
    MaxPooling2D(2,2),

    Flatten(),
    Dense(128, activation='relu'),
    Dense(2, activation='softmax')
])

model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

model.fit(X, y, epochs=5)

model.save("drowsiness_model.h5")
print("Model saved!")