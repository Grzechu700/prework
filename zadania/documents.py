class DocumentRaw:
    def __init__(self, doc_id: str, content: str, tags:list[str] | None = None) -> None:
        self.doc_id = doc_id
        self.content = content
        self.tags = tags if tags is not None else []

    def word_count(self) -> int:
        return len(self.content.split())

    def add_tag(self, tag: str) -> None:
        if tag not in self.tags:
            self.tags.append(tag)

    def __str__(self) -> str:
        return f"[{self.doc_id}] {self.content[:20]}... (tagi: {', '.join(self.tags)})"

    def __repr__(self) -> str:
        return f"DocumentRaw(doc_id={self.doc_id!r}, content={self.content!r})"


class SignedDocument(DocumentRaw):
    def __init__(self, doc_id: str, content: str, tags: list[str] | None = None, signature: str | None = None) -> None:
        super().__init__(doc_id, content, tags)
        self.signature = signature

doc = SignedDocument("DOC-101", "Umowa poufnosci NDA zawarta miedzy stronami", signature="Marcin Grzechnik")
doc.add_tag("poufne")
doc.add_tag("poufne") # drugi raz ten sam tag: metoda go pominie
print(doc.word_count())
print(doc.tags)
print(doc)
print([doc])
print(doc.signature)