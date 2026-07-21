from pathlib import Path

from langchain_community.document_loaders import UnstructuredPowerPointLoader


class PPTLoader:

    @staticmethod
    def load(filepath: Path):

        loader = UnstructuredPowerPointLoader(str(filepath))

        return loader.load()