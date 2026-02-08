# Semantic Document Retrieval System (RAG – Retrieval Only)

## Overview

This project implements a backend-only semantic document retrieval system.

It retrieves the **Top-K most semantically relevant document chunks** for a given user query.

This implementation focuses strictly on the **retrieval component of RAG**.  
No LLM-based text generation is used.

The system demonstrates:

- Document loading
- Configurable text chunking
- Embedding generation
- Vector similarity search
- Structured Top-K retrieval with metadata

---

## Architecture

User Query  
↓  
Query Embedding (HuggingFace Model)  
↓  
Vector Similarity Search (FAISS)  
↓  
Top-K Relevant Chunks  
↓  
Return Chunk Text + Metadata  

---

## Functional Flow

1. Load PDF document using LangChain loader.
2. Split document into overlapping chunks.
3. Convert chunks into embeddings.
4. Store embeddings in FAISS vector database.
5. Embed user query using the same model.
6. Perform similarity search.
7. Return Top-K most relevant chunks.

---

## Chunking Strategy

- Chunk Size: 500 characters  
- Overlap: 100 characters  
- Split using `RecursiveCharacterTextSplitter`  

### Why overlap?

Overlap preserves context between chunks and prevents semantic loss at boundaries.

### Metadata Retained:

- Document Name  
- Page Number  
- Chunk ID  

Each chunk maintains its source and page reference.

---

## Embedding Model

Model used:  
sentence-transformers/all-MiniLM-L6-v2  

### Reason for choosing this model:

- Free and open-source  
- Lightweight and fast  
- Strong semantic similarity performance  
- No API key required  
- Works locally  

Both document chunks and user queries use the same embedding model.

---

## Vector Database

Vector Store Used: FAISS (Facebook AI Similarity Search)

### Reason:

- Fully local (no cloud dependency)
- Fast in-memory similarity search
- Easy integration with LangChain
- Suitable for small to medium-scale projects

FAISS stores embeddings along with metadata.

---

## Configuration Parameters

```python
PDF_PATH = "data/example.pdf"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100
TOP_K = 3
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


## How to Run
1. Create virtual environment:
python -m venv venv

2. Activate environment:
venv\Scripts\activate

3. Install dependencies:
pip install -r requirements.txt

4. Run the project:
python main.py

5.Enter user queries in terminal.


## Sample Queries 
1. What are the responsibilities of top management? 
2. What does ISO 27001 say about risk assessment?
3. What are the requirements for information security policy?


## Query - 1 

Query (type 'exit' to quit): What are the responsibilities of management?
Top 3 Relevant Chunks
==============================

Result 1
----------------------------------------

Chunk Text:

security are assigned and communicated within the organization.
Top management shall assign the responsibility and authority for:
a) ensuring that the information security management system conforms to the requirements of this
document;
b) reporting on the performance of the information security management system to top management.
NOTE Top management can also assign responsibilities and authorities for reporting performance of the      
Score    : 0.8032
Source : Data/example.pdf
Page     : 8
Chunk ID : 57

================================================================================

Result 2
----------------------------------------

Chunk Text:

allocated according to the organization needs.
5.3 Segregation of duties Control
Conflicting duties and conflicting areas of responsibility shall be seg -
regated.
5.4 Management responsibilities Control
Management shall require all personnel to apply information security
in accordance with the established information security policy, top -
ic-specific policies and procedures of the organization.
5.5 Contact with authorities Control
Score    : 0.9181
Source : Data/example.pdf
Page     : 16
Chunk ID : 101

================================================================================

Result 3
----------------------------------------

Chunk Text:

areas of responsibility.
NOTE Reference to “business” in this document can be interpreted broadly to mean those activities that are 
core to the purposes of the organization’s existence.
NOTE Reference to “business” in this document can be interpreted broadly to mean those activities that are 
core to the purposes of the organization’s existence.
core to the purposes of the organization’s existence.
   © ISO/IEC 2022 – All rights reserved
   © ISO/IEC 2022 – All rights reserved

2
--``,,,,,``````,,,,,`,`,`,`,,`,-`-`,,`,,`,`,,`---
Score    : 1.0144
Source : Data/example.pdf
Page     : 7
Chunk ID : 54

================================================================================

## Query - 2

Query (type 'exit' to quit): What does ISO 27001 say about risk assessment?

==============================
Top 3 Relevant Chunks
==============================

Result 1
----------------------------------------

Chunk Text:

ISO/IEC 27001:2022(E)
6.1.2  Information security risk assessment
The organization shall define and apply an information security risk assessment process that:
a) establishes and maintains information security risk criteria that include:
1) the risk acceptance criteria; and
2) criteria for performing information security risk assessments;
b) ensures that repeated information security risk assessments produce consistent, valid and
comparable results;
c) identifies the information security risks:
Score    : 0.5302
Source : Data/example.pdf
Page     : 9
Chunk ID : 61

================================================================================

Result 2
----------------------------------------

Chunk Text:

ISO/IEC 27001:2022(E)
The organization shall control planned changes and review the consequences of unintended changes,
taking action to mitigate any adverse effects, as necessary.
The organization shall ensure that externally provided processes, products or services that are relevant   
to the information security management system are controlled.
8.2  Information security risk assessment
The organization shall perform information security risk assessments at planned intervals or when
Score    : 0.6799
Source : Data/example.pdf
Page     : 13
Chunk ID : 84

================================================================================

Result 3
----------------------------------------

Chunk Text:

— Monitoring, measurement, analysis and evaluation
— Monitoring, measurement, analysis and evaluation
[4] ISO/IEC 27005, Information security, cybersecurity and privacy protection — Guidance on
[4] ISO/IEC 27005, Information security, cybersecurity and privacy protection — Guidance on
managing information security risks
[5] ISO 31000:2018, Risk management — Guidelines
© ISO/IEC 2022 – All rights reserved

19
--``,,,,,``````,,,,,`,`,`,`,,`,-`-`,,`,,`,`,,`---
Score    : 0.7059
Source : Data/example.pdf
Page     : 24
Chunk ID : 150

================================================================================

## Query - 3

Query (type 'exit' to quit): What are the requirements for information security policy?

==============================
Top 3 Relevant Chunks
==============================

Result 1
----------------------------------------

Chunk Text:

a) be consistent with the information security policy;
b) be measurable (if practicable);
c) take into account applicable information security requirements, and results from risk assessment 
and risk treatment;
d) be monitored;
e) be communicated; 
f) be updated as appropriate;
g) be available as documented information.
The organization shall retain documented information on the information security objectives.
Score    : 0.5386
Source : Data/example.pdf
Page     : 10
Chunk ID : 69

================================================================================

Result 2
----------------------------------------

Chunk Text:

d) includes a commitment to continual improvement of the information security management system.
The information security policy shall:
e) be available as documented information;
f) be communicated within the organization;
g) be available to interested parties, as appropriate.
5.3  Organizational roles, responsibilities and authorities
Top management shall ensure that the responsibilities and authorities for roles relevant to information
Score    : 0.5792
Source : Data/example.pdf
Page     : 8
Chunk ID : 56

================================================================================

Result 3
----------------------------------------

Chunk Text:

document also includes requirements for the assessment and treatment of information security risks
tailored to the needs of the organization. The requirements set out in this document are generic and are
intended to be applicable to all organizations, regardless of type, size or nature. Excluding any of the
requirements specified in Clauses 4 to 10 is not acceptable when an organization claims conformity to
this document.
2  Normative references
Score    : 0.6084
Source : Data/example.pdf
Page     : 6
Chunk ID : 44

================================================================================