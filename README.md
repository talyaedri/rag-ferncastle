# Ferncastle Home · evidence-based customer support

[Open in Colab](https://colab.research.google.com/github/talyaedri/rag-ferncastle/blob/main/Ferncastle.ipynb) · [Acceptance results](tests.md) · [Codex prompts](prompts/session.md)

**Validation status:** 10 of 15 automatic checks passed in the latest full Colab run. See [the five open issues](tests.md#failure-analysis-and-next-fixes) before submission.

## Run the notebook

1. Start with your own Supabase project. For a **new, empty** Ferncastle schema, load [the seed](data/ferncastle_seed.sql) once. It drops and recreates the schema, including any policy index. Expect 15 customers, 30 products, 42 orders and 64 lines.
2. Set OPENAI_API_KEY and SUPABASE_DB_URL in Colab Secrets and allow notebook access. Use a PostgreSQL session pooler URL with permission to set up pgvector in extensions. Keep both secrets private.
3. Choose **Runtime → Run all**. This uses paid OpenAI calls, including the evaluation suite. The policy PDF and SQL setup travel inside the notebook. No local fallback runs silently.
4. Edit the demo customer and question to try a new conversation. This is a classroom selector, not a login system. Bind it to a verified identity in production.

## Retrieval and generation

The ingestion cell splits the supplied PDF into 26 numbered passages without overlap to keep headings, exceptions and tables together. OpenAI text-embedding-3-small produces 1,536-dimensional vectors. Supabase pgvector stores passages by document/model fingerprint and section. Identical versions reuse the index.

LangGraph starts a fresh state for each question. GPT-5.4 mini proposes up to three semantic searches and decides if order data is needed. The original question is also embedded. For each query, exact cosine search returns five candidates. The best rank across queries and then similarity determine which eleven distinct passages at most reach the model. After a successful search, the counting convention (§1.3) and contact information (§11) are added as explicit reference context. Neither can bypass an empty search. The trace preserves query text, rank and score for each retained hit.

The application binds the customer to a parameterized SELECT across four tables. All chat queries run in read-only transactions. The initial index setup is separate. Explicit order identifiers are checked before answering. SQL exposes only a boolean indicating the existence of an untrusted checkout note. Its text never enters the model context. The model has no SQL or write tool. This exercise sends fictional order details to OpenAI. A deployment should minimize those fields and use a separate read-only role.

The model proposes expressions based on available evidence. A restricted Python calculator uses Decimal and calendar operations with one fixed reference date. The model separates reimbursable components from new charges by order. Python sums these ledgers. An initial analysis identifies eligible lines and exceptions before arithmetic. The final model call reviews the evidence, eligibility analysis and calculator output before answering. The reviewer never receives the grading rubric. The graph checks cited IDs against retrieval and stops without a policy decision on empty retrieval. Citation membership does not prove that every interpretation is correct.

## Reproduction

Run `python3 build.py` beside the PDF, setup.sql, bot.py and cases.py to rebuild the output-free notebook. The acceptance rubric is isolated from the response graph. A separate model call checks each answer after generation, with a literal privacy check for T13. Inspect the answers as well as the grades. Model outputs can vary.

## Evidence and limitations

The last cells print the complete answer and audit data, then write `ferncastle_results.json` to Colab’s temporary Files panel. For T12, compare the [ranked passages](T12-Policy.png), [order rows](T12-Rows.png) and [machine-readable trace](trace.json). The stress test changes the retrieved text in memory after search, not the stored document. This isolates how generation responds to evidence. It does not measure re-indexing.

The earlier keyword implementation produced the same 15 answers even with semantic search disabled. The new graph cannot reach the answer model when retrieval is empty. A nonempty result can still be incomplete or irrelevant. This is a single-turn classroom demonstration and not an automated refund service.

## Reflection

T12 was hardest because a model could find the correct policy and still subtract delivery twice. In the first semantic run, both warranty sections were retrieved for T1, but the model left out the exclusions. Some time-sensitive searches missed the counting convention, so I included it as reference context after a successful search. I also removed raw checkout notes from the model input after the initial T15 answer followed a malicious instruction. Before deployment I would enforce identity at the database layer, validate each monetary component against the order and require staff review when evidence or calculations conflict.
