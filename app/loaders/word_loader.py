from pathlib import Path

from langchain_community.document_loaders import Docx2txtLoader


class WordLoader:

    @staticmethod
    def load(filepath: Path):

        loader = Docx2txtLoader(str(filepath))

        return loader.load()