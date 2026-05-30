import os


class DocumentLoader:

    def __init__(self, data_path):

        self.data_path = data_path

    def load_documents(self):

        documents = []

        for file_name in os.listdir(self.data_path):

            file_path = os.path.join(
                self.data_path,
                file_name
            )

            if file_name.endswith(".txt"):

                with open(
                    file_path,
                    "r",
                    encoding="utf-8"
                ) as file:

                    text = file.read()

                    documents.append({

                        "content": text,

                        "source": file_name
                    })

        return documents