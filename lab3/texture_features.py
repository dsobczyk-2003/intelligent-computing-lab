import numpy as np
import os
import pandas as pd
from skimage.feature import graycomatrix, graycoprops
from skimage import io, color
from skimage.util import img_as_ubyte

distances = [1, 3, 5]
angles = [0, np.pi / 4, np.pi / 2, 3 * np.pi / 4]
angle_names = ['0', '45', '90', '135']
properties = ['dissimilarity', 'correlation', 'contrast', 'energy', 'homogeneity', 'ASM']

def compute_features(sample):
    gray = color.rgb2gray(sample)
    gray = img_as_ubyte(gray)
    gray = gray // 4

    glcm = graycomatrix(gray, distances=distances, angles=angles, levels=64, symmetric=True, normed=True)

    features = []
    for prop in properties:
        values = graycoprops(glcm, prop).flatten()
        features.extend(values)

    return features

samples_folder = 'texture_samples'
data = []

for category in os.listdir(samples_folder):
    category_folder = os.path.join(samples_folder, category)
    print(category_folder)

    for file_name in os.listdir(category_folder):
        sample_path = os.path.join(category_folder, file_name)
        sample = io.imread(sample_path)

        features = compute_features(sample)
        features.append(category)
        data.append(features)

print(len(data), len(data[0]))

columns = []
for prop in properties:
    for d in distances:
        for angle in angle_names:
            columns.append(f'{prop}_d{d}_{angle}')
columns.append('category')

df = pd.DataFrame(data, columns=columns)
print(df)

df.to_csv('texture_features.csv', index=False)
