from PIL import Image
import os


def load_images(folder_path):

    images=[]

    for file in os.listdir(folder_path):

        if file.lower().endswith(
            (".jpg",".png",".jpeg")
        ):

            path=os.path.join(
                folder_path,
                file
            )

            img=Image.open(
                path
            )

            images.append(
                {
                    "filename":file,
                    "image":img
                }
            )

    return images


if __name__=="__main__":

    data=load_images(
        "data/images"
    )

    print(
        "Images loaded:",
        len(data)
    )