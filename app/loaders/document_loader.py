

    # @staticmethod
    # def load(filepath: Path):

    #     suffix = filepath.suffix.lower()

    #     if suffix == ".pdf":
    #         return PDFLoader.load(filepath)

    #     elif suffix == ".docx":
    #         return WordLoader.load(filepath)

    #     elif suffix == ".pptx":
    #         return PPTLoader.load(filepath)

    #     elif suffix == ".xlsx":
    #         return ExcelLoader.load(filepath)

    #     elif suffix == ".txt":
    #         return TextFileLoader.load(filepath)

    #     elif suffix == ".csv":
    #         return CSVFileLoader.load(filepath)

    #     elif suffix == ".md":
    #         return MarkdownLoader.load(filepath)

    #     elif suffix in [".html", ".htm"]:
    #         return HTMLLoader.load(filepath)
        
    #     elif suffix in [".png", ".jpg", ".jpeg", ".bmp", ".tiff"]:
    #         return ImageLoader.load(filepath)

    #     raise ValueError(
    #         f"Unsupported file type: {suffix}"
from pathlib import Path

# ---------------------------------------------------------
# Legacy loaders (kept for fallback if needed)
# ---------------------------------------------------------
# from app.loaders.pdf_loader import PDFLoader
# from app.loaders.word_loader import WordLoader
# from app.loaders.ppt_loader import PPTLoader
# from app.loaders.excel_loader import ExcelLoader
# from app.loaders.text_loader import TextFileLoader
# from app.loaders.csv_loader import CSVFileLoader
# from app.loaders.markdown_loader import MarkdownLoader
# from app.loaders.html_loader import HTMLLoader
# from app.loaders.image_loader import ImageLoader

# ---------------------------------------------------------
# Enterprise Parser
# ---------------------------------------------------------
from app.parsers.enterprise_parser import EnterpriseParser


class DocumentLoader:

    SUPPORTED_EXTENSIONS = {
        ".pdf",
        ".docx",
        ".pptx",
        ".xlsx",
        ".txt",
        ".csv",
        ".md",
        ".html",
        ".htm",
        ".png",
        ".jpg",
        ".jpeg",
        ".bmp",
        ".tiff",
    }

    @staticmethod
    def load(filepath: Path):

        suffix = filepath.suffix.lower()

        if suffix not in DocumentLoader.SUPPORTED_EXTENSIONS:
            raise ValueError(
                f"Unsupported file type: {suffix}"
            )

        # ---------------------------------------------------------
        # Enterprise Parser automatically detects the document type
        # and preserves structure (titles, tables, paragraphs, etc.)
        # ---------------------------------------------------------
        return EnterpriseParser.parse(filepath)