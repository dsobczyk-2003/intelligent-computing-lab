import os
from skimage import io


def cut_samples(photos_folder, samples_folder, sample_size):
    for category in os.listdir(photos_folder):
        category_folder = os.path.join(photos_folder, category)
        print(category_folder)

        samples_category_folder = os.path.join(samples_folder, category)
        os.makedirs(samples_category_folder, exist_ok=True)
        sample_number = 0

        for photo in os.listdir(category_folder):
            photo_path = os.path.join(category_folder, photo)
            image = io.imread(photo_path)
            print(photo_path, image.shape)

            width = image.shape[1]
            height = image.shape[0]

            for y in range(0,height-sample_size + 1, sample_size):
                for x in range(0, width-sample_size + 1, sample_size):
                    sample = image[y:y+sample_size, x:x+sample_size]

                    sample_name = f'{category}_{sample_number}.png'
                    sample_path = os.path.join(samples_category_folder, sample_name)
                    io.imsave(sample_path, sample, check_contrast=False)
                    sample_number = sample_number + 1

            print(sample.shape)

cut_samples('texture_photos', 'texture_samples', 128)




