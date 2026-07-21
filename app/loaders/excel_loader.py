from pathlib import Path

from langchain_community.document_loaders import UnstructuredExcelLoader


class ExcelLoader:

    @staticmethod
    def load(filepath: Path):

        loader = UnstructuredExcelLoader(str(filepath))

        return loader.load()