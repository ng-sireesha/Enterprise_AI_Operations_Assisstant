from pathlib import Path

from langchain_community.document_loaders import CSVLoader


class CSVFileLoader:

    @staticmethod
    def load(filepath: Path):

        loader = CSVLoader(str(filepath))

        return loader.load()