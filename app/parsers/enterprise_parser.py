from pathlib import Path

from langchain_core.documents import Document

from unstructured.partition.auto import partition


class EnterpriseParser:

    @staticmethod
    def parse(filepath: Path):

        elements = partition(filename=str(filepath))

        documents = []

        for element in elements:

            text = str(element).strip()

            if not text:
                continue

            metadata = dict(element.metadata.to_dict())

            metadata["element_type"] = element.category

            documents.append(

                Document(
                    page_content=text,
                    metadata=metadata
                )

            )

        return documents