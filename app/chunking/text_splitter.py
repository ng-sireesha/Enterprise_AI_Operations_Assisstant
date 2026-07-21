from app.splitters.semantic_splitter import SemanticSplitter


class TextSplitter:

    @staticmethod
    def split(documents):

        return SemanticSplitter.split(documents)