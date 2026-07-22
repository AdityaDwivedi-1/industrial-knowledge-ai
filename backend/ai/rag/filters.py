from qdrant_client.http.models import FieldCondition, Filter, MatchValue


class MetadataFilter:
    """
    Builds Qdrant metadata filters.
    """

    @staticmethod
    def build(
        document_name: str | None = None,
        page_number: int | None = None,
    ) -> Filter | None:

        conditions = []

        if document_name:
            conditions.append(
                FieldCondition(
                    key="document",
                    match=MatchValue(value=document_name),
                )
            )

        if page_number is not None:
            conditions.append(
                FieldCondition(
                    key="page",
                    match=MatchValue(value=page_number),
                )
            )

        if not conditions:
            return None

        return Filter(
            must=conditions
        )