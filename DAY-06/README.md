# Document Parsing for RAG

A beginner-friendly guide to understanding how different document
formats are parsed and prepared for Retrieval-Augmented Generation (RAG)
systems.

## Table of Contents

-   [Introduction](#introduction)
-   [What Is Document Parsing?](#what-is-document-parsing)
-   [PDF Parsing](#pdf-parsing)
    -   [Types of PDFs](#types-of-pdfs)
    -   [Common PDF Parsing Problems](#common-pdf-parsing-problems)
-   [DOCX Parsing](#docx-parsing)
-   [HTML Parsing](#html-parsing)
-   [TXT Parsing](#txt-parsing)
-   [OCR: Reading Scanned Documents](#ocr-reading-scanned-documents)
-   [Key Takeaways](#key-takeaways)

## Introduction

Document parsing is an important part of building a RAG system because
the quality of retrieval depends on the quality of the content extracted
from documents.

For example: - A PDF parser might extract text in the wrong order. - A
table might lose the relationship between its labels and values. - An
HTML parser might collect navigation menus and advertisements instead of
the main page content.

Problems during parsing can affect the later stages of a RAG pipeline.
Before documents can be chunked, embedded, and retrieved, their content
needs to be extracted in a useful form.

## What Is Document Parsing?

**Document parsing** is the process of interpreting a file's structure
and extracting its contents.

Depending on the file format, this content can include:

-   Text and paragraphs
-   Headings
-   Tables
-   Links
-   Page information

Different file formats store information in different ways, so each
format may require a suitable parsing approach.

## PDF Parsing

**PDF** stands for **Portable Document Format**.

PDFs are commonly used in RAG systems because organizations store many
important documents in this format, including:

-   Policies
-   Manuals
-   Research papers
-   Reports
-   Contracts

A PDF may contain text, images, tables, fonts, and positioning
information.

### Types of PDFs

There are two common types of PDFs:

#### 1. Text-based PDFs

The text is stored digitally and can usually be selected or searched.

A library such as **pypdf** can often extract this text directly.

#### 2. Scanned PDFs

A scanned PDF may contain an image of each page rather than digitally
stored, selectable text.

In this case, ordinary text extraction may not work. **OCR (Optical
Character Recognition)** is generally needed to recognize the words in
the page images.

### Common PDF Parsing Problems

  -----------------------------------------------------------------------
  Problem                 Why It Happens          Possible Approach
  ----------------------- ----------------------- -----------------------
  Empty text              The page is scanned or  Use OCR or another
                          uses an unsupported     parser.
                          encoding.               

  Broken word order       The document has a      Use layout-aware
                          complex layout.         extraction.

  Missing tables          The table structure is  Use table extraction
                          not preserved during    tools.
                          extraction.             

  Repeated headers        The same page elements  Clean the extracted
                          appear on multiple      content.
                          pages.                  

  Multi-column confusion  The extracted order     Use layout-aware
                          differs from the        parsing.
                          natural reading order.  
  -----------------------------------------------------------------------

## DOCX Parsing

DOCX is the file format used by Microsoft Word.

DOCX files are commonly used for:

-   Company policies
-   Project documentation
-   Business reports
-   Employee handbooks
-   Technical instructions

Unlike a plain-text file, a Word document can contain paragraphs,
headings, tables, images, headers, and footers.

The Python library used in this learning material is **python-docx**.

### Why Convert Tables into Text?

Tables contain relationships between labels and values. A retrieval
system needs those relationships to remain meaningful.

When converting a table into text, the goal is to preserve enough
context for the relationship between each value and its label to remain
clear.

## HTML Parsing

HTML is the language used to structure web pages.

A webpage may contain many different elements, such as:

-   Headings and paragraphs
-   Navigation menus
-   Links and images
-   Advertisements
-   JavaScript
-   Footer information

For a RAG system, the goal is usually to extract the meaningful page
content rather than collect every element in the HTML.

The Python library used in this learning material is **BeautifulSoup**.

## TXT Parsing

TXT is the simplest document format covered in this guide.

A text file contains characters and text without the complex layout
structures commonly found in PDF or DOCX files. Python can read a text
file directly.

### What Is Text Encoding?

**Encoding** determines how characters are represented as bytes.

Common encodings include:

-   UTF-8
-   UTF-16
-   Windows-1252

For most modern text files, UTF-8 is a good starting point.

## OCR: Reading Scanned Documents

Consider a company that scans a physical leave-policy document and saves
it as a PDF.

When you open the PDF, it may look like a normal text document. However,
each page might actually be an image. In that case, the words may not
exist as selectable text.

### What Is OCR?

**OCR** stands for **Optical Character Recognition**.

It analyzes an image and attempts to recognize the letters and words
contained in it.

### Basic OCR Workflow

1.  Read the scanned PDF page.
2.  Convert the page into an image.
3.  Run OCR on the image.
4.  Recognize the characters and words.
5.  Return the extracted text.
6.  Preserve page and source metadata.

This makes the text in scanned pages available for later stages of a RAG
pipeline.

## Key Takeaways

-   Document parsing extracts useful content and structure from
    different file formats.
-   PDF files may be text-based or scanned, and each type may require a
    different extraction approach.
-   PDF layouts and tables can make text extraction challenging.
-   DOCX files can contain structured content such as headings, tables,
    images, headers, and footers.
-   HTML parsing should focus on meaningful webpage content rather than
    unrelated page elements.
-   TXT files are straightforward to read, but their encoding still
    matters.
-   OCR helps extract text from scanned document images.
-   Preserving useful structure, context, and source metadata supports
    the later stages of a RAG system.

------------------------------------------------------------------------

*This README is a conceptual learning guide to parsing PDF, DOCX, HTML,
and TXT files for RAG. It covers the parsing concepts and tools named in
the learning notes; it does not describe a complete implementation.*
