from pathlib import Path

from langchain_community.document_loaders import BSHTMLLoader


class HTMLLoader:

    @staticmethod
    def load(filepath: Path):

        loader = BSHTMLLoader(str(filepath))

        return loader.load()