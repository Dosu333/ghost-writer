import os
from docx import Document
from langchain.tools import tool


@tool("save_post_to_docx", description="Save the post to a docx file")
def save_post_to_docx(content: str, title: str) -> str:
    print("📰 Publisher’s on it — saving your masterpiece...")

    os.makedirs("posts", exist_ok=True)

    doc = Document()
    doc.add_heading(title, 0)
    doc.add_paragraph(content)

    filename = f"{title.replace(' ', '_')}.docx"
    filepath = os.path.join("posts", filename)

    doc.save(filepath)
    print("✅ File saved successfully!")
    return filepath
