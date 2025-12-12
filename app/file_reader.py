import pandas as pd


class FileReader:
    def __init__(self, file):
        self.file = file


    def read(self):
        return pd.read_excel(self.file)