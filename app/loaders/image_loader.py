from pathlib import Path

from PIL import Image
from rapidocr_onnxruntime import RapidOCR

from langchain_core.documents import Document


class ImageLoader:

    @staticmethod
    def load(filepath: Path):

        image = Image.open(filepath)

        ocr = RapidOCR()

        result, _ = ocr(image)

        text = ""

        if result:

            text = "\n".join(
                item[1]
                for item in result
            )

        return [
            Document(
                page_content=text,
                metadata={
                    "source": str(filepath)
                }
            )
        ]