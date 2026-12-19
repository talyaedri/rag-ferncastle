# Ferncastle Home · policy and order support

[Open the notebook in Colab](https://colab.research.google.com/github/talyaedri/rag-ferncastle/blob/main/Ferncastle.ipynb) · [15 full answers](tests.md) · [Codex prompts](prompts/session.md)

Choose **Runtime → Run all**. The notebook includes the original policy PDF and fictional CSV files, so a fresh runtime needs no Drive mount or checkout. Edit the customer and message in **Try a question**. This is a classroom identity selector. A deployed application must derive the ID from an authenticated session.

## Connections

For live orders, run the supplied seed once in your own Supabase SQL Editor **only on a new schema**. The original SQL drops any existing ferncastle schema. Check counts of 15 customers, 30 products, 42 orders and 64 lines. Add the session pooler connection string as SUPABASE_DB_URL in Colab Secrets and grant notebook access. Use a dedicated SELECT-only role in production. Without the secret the notebook loads the equivalent CSV data into in-memory SQLite and enables query_only. Check the printed backend before testing.

OPENAI_API_KEY enables GPT-4.1 mini for query classification and expansion. The label is checked against a closed list. The model sees the message only, never database records, order notes or credentials. Known intents take precedence over model suggestions. The reproducible offline path uses lexical classification and extractive generation. The recorded tests use this path. The hosted classifier and live Colab connection have not been exercised.

## How it works

- **Retrieval.** The PDF is split at numbered headings into 26 passages, with zero overlap so tables remain intact. A local sparse TF-IDF embedding model doubles heading emphasis by adding two heading copies. An in-memory dictionary stores unit vectors. Cosine similarity selects four passages per question. Definitions, counting and contact are always available. Intent-specific section lookups add exceptions missed by lexical matches, such as clearance and pickup rules. No full-document prompt is sent.
- **Orders.** A single parameterized join reads only the selected customer's rows inside a read-only PostgreSQL transaction or SQLite connection. The model cannot submit SQL. Explicit order IDs are checked against those results. Unknown and inaccessible IDs receive the same response. Checkout notes are untrusted data.
- **Answers.** Python reads amounts, percentages, periods and warranty text from passages and combines them with database facts. Decimal arithmetic handles dollars and calendar dates use the single TODAY constant. Templates rely on English headings and phrasing. A revised PDF needs parser regression tests. This single-turn demo cannot execute changes.
- **Audit.** The last cell prints exact matches, supporting passages and rows. T12 evidence includes [policy screenshot](T12-Policy.png), [rows screenshot](T12-Rows.png) and [raw local trace](trace.json). Treat traces as private outside this fictional dataset.

## Reflection

T12 was hardest because two lamps share a pickup with a table while a clearance rug contributes nothing. Computing a subtotal before charging pickup avoids deducting it twice. The first run routed T14 to damage because “student” contains “dent”, so the correct delivery passage was missing from the supporting context. That was a routing failure, and the offline run cannot establish the hosted model’s error rate. Before launch I would enforce customer isolation with authenticated database roles, redact logs and test ambiguous product names and revised policy wording.
