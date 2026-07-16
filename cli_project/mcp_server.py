from mcp.server.fastmcp import FastMCP
import re
from pydantic import Field

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

# TODO: Write a tool to read a doc
@mcp.tool(
    name = "read_doc",
    description = " Read the contents of a document given its ID.")
def read_doc(doc_id: str = Field(description = "The ID of the document to read.")) -> str:

    if doc_id in docs:
        return docs[doc_id]
    else:
        return f"Document with ID '{doc_id}' not found."

@mcp.tool(
    name = "edit_doc",
    description = "edit the contents of a document given its ID and new content."   
)
def edit_doc(doc_id: str = Field(description = "The ID of the document to edit."), new_content: str = Field(description = "The new content for the document."), old_str : str = Field(description = "The old content to be replaced.")) -> str:
    if doc_id in docs:
        docs[doc_id] = docs[doc_id].replace(old_str, new_content)
        print(docs[doc_id])
        return f"Document with ID '{doc_id}' has been updated as follows: {docs[doc_id]}"
    else:
        return f"Document with ID '{doc_id}' not found."


# TODO: Write a tool to edit a doc
# TODO: Write a resource to return all doc id's
# TODO: Write a resource to return the contents of a particular doc
# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
