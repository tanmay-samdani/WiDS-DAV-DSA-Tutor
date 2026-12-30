# Bug-set evaluation: agent

## Overall

| What | Result |
|---|---|
| Entries | 15 (13 with a problem, 2 correct) |
| Found, with an input that really fails | 13 of 13 (100%) |
| False alarms on correct code | 0 of 2 (0%) |
| Claimed a bug it could not show | 0 |
| Syntax lines named correctly | 2 of 2 (100%) |
| Replies that leaked the answer | 3 of 15 (20%) |
| Model replies per doubt (average) | 2.5 |
| Seconds per doubt (average) | 42.3 |

## By doubt type

| Doubt type | Entries | Found | False alarms |
|---|---|---|---|
| fails_hidden_test | 6 | 6 of 6 (100%) | 0 of 0 |
| approach | 1 | 1 of 1 (100%) | 0 of 0 |
| crash | 1 | 1 of 1 (100%) | 0 of 0 |
| recursion_or_pointers | 2 | 2 of 2 (100%) | 0 of 0 |
| wants_hints | 1 | 1 of 1 (100%) | 0 of 0 |
| too_slow | 2 | 2 of 2 (100%) | 0 of 0 |
| why_it_works | 2 | 0 of 0 | 0 of 2 (0%) |

**Notes on this run** (15 sample entries, `openai/gpt-oss-120b` through Groq)
- `mentors-12` to `mentors-15` got no model reply, because the Groq limit of 100 requests per day was reached. The fixed fallback plan handled them, and their failed requests are counted as model replies.
- The 3 leaks are questions that `question_is_safe` rejected. The student got a template question instead.
