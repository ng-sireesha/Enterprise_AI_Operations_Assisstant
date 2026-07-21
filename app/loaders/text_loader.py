from pathlib import Path

from langchain_community.document_loaders import TextLoader


class TextFileLoader:

    @staticmethod
    def load(filepath: Path):

        loader = TextLoader(str(filepath))

        return loader.load()