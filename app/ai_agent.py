
def analyze_document(document_text):

    if not document_text.strip():
        return "The document is empty."

    word_count = len(document_text.split())

    return {
        "word_count": word_count,
        "message": "Document analysis completed successfully."
    }
