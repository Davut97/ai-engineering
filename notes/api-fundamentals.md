# API fundamentals

Notes from the Anthropic API fundamentals course. Write each answer in 1 to 2 lines, in your own words.

## Lesson 01: Getting started

- **How the API key gets loaded:**
stored in .env and loaded load_dotenv()
- **The 3 required parameters of `messages.create`:**
model max_tokens messages
- **Where the system prompt goes on Claude (vs Ollama/OpenAI):**
claude system="", in the others "role":"system", 
- **Where the answer text is in the response, and why `content` is a list:**
response.content[0].text.content becasue there might be another type of response like tools
- **Where the token counts are in the response:**
response.usage.input_tokens and response.usage.output_tokens
- **What `stop_reason` tells me (`end_turn` vs `max_tokens`):**
stop_reason: end_turn means the model finished naturally. max_tokens means it hit your limit and the answer was cut off.
- **What a 404 `not_found_error` on a model means, and how I fixed it:**

## Lesson 02: Messages format

- **Rules for the messages list (order, which role comes first):**
- **Zero-shot vs few-shot prompting:**
- **Prefill ("putting words in Claude's mouth"):**
- **How my chatbot remembers the conversation:**
- **Why input tokens grow every turn:**

## Open questions

- History grows forever. How do real apps handle long chats? (trim, summarise?)
