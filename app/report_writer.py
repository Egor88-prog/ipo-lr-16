class ReportWriter:
    def __init__(self, dataframe):
        self.df = dataframe

    def save(self, path):
        self.df.to_excel(path, index=False)

