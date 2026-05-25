import os

# Get project backend folder path automatically
BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

def load_text_data(folder_path):

    full_path = os.path.join(
        BASE_DIR,
        folder_path
    )

    documents=[]

    for file in os.listdir(full_path):

        if file.endswith(".txt"):

            path=os.path.join(
                full_path,
                file
            )

            with open(
                path,
                "r",
                encoding="utf-8"
            ) as f:

                text=f.read()

            documents.append(
                {
                    "filename":file,
                    "content":text
                }
            )

    return documents