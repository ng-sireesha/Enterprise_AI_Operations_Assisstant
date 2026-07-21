from pathlib import Path

from langchain_community.document_loaders import TextLoader


class MarkdownLoader:

    @staticmethod
    def load(filepath: Path):

        loader = TextLoader(str(filepath))

        return loader.load()