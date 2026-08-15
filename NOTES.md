# PROJECT 01 — NOTES (read this after you run main.py)

This file explains every concept in `main.py`. Read it top to bottom.

## 1. The virtual environment (.venv)
Python projects are kept in a "sandbox" so one project's libraries don't
break another. `uv venv` created `.venv/`. `uv pip install openai` put the
`openai` package INSIDE it.

To use it:  `.venv/bin/python main.py`
(Or `source .venv/bin/activate` once, then just `python`.)

## 2. Secrets and .env
Your API key is a password. If you paste it into code and push to GitHub,
bots steal it in seconds and spend your money.
So: the key lives in `.env` (git-ignored), and code reads it with
`os.getenv("DEEPSEEK_API_KEY")`. Never commit `.env`.

## 3. What "client" means
`OpenAI(api_key=..., base_url="https://api.deepseek.com")`
You're using the `openai` library, but pointing it at DeepSeek's servers.
DeepSeek (and many others) "speak the OpenAI dialect" — so one library
works for many providers. This is a HUGE job skill: know how to swap
providers by changing `base_url`.

## 4. The two message roles
- `system`: the standing instructions to the model ("you are a tutor").
- `user`: the actual question.
Later you'll also see `assistant` (the model's own replies, used for
multi-turn memory).

## 5. `temperature`
0.0 = boring/deterministic, 1.0+ = creative/random. For facts and code,
go low (0.0–0.3). For brainstorming, go high (0.7–1.0).

## 6. Tokens (this is what the script asks about)
LLMs don't read words — they read "tokens" (roughly: chunks of a word,
or whole common words). `usage.prompt_tokens` = how many tokens YOUR
question cost; `completion_tokens` = how many the model wrote. You pay
per token — that's why this number matters.

## 7. `response.choices[0].message.content`
The whole response is a big nested object (JSON). The actual text you
want is buried at `.choices[0].message.content`. Learning to navigate
nested JSON is 90% of working with APIs.

## YOUR TURN (do these, then push to GitHub)
1. Change the `user` question to something YOU care about (WOW Market,
   MNSPS, or crypto). Re-run.
2. Change the system prompt to make the model answer in Arabic.
3. Add a second question and print both answers.
4. Change `temperature` to 0.0 and 1.5, and watch how the answer changes.
