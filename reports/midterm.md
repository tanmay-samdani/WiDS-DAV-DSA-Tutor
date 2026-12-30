# Midterm report

Name: Tanmay Samdani
Roll number: 25B0307
Improvement option (A, B, C or D): none, the optional Part 2 was skipped

**Preliminary version.** The hidden doubts have not been run yet, so section 1 and the hidden-doubt results are pending.

**How AI was used:** Claude Code wrote the code for the tutor and helped with testing. The text of this report was
written with help from ChatGPT and Claude Code, using the real test results. I still need to confirm or rewrite it in my
own words before the final version.

## 1. How my tutor answered one doubt

**Pending.** To be filled in after the hidden doubts are run:
- the doubt
- the tools that ran, in order
- the tutor's reply

## 2. My improvement and its numbers

Part 2 was skipped, so this is one weakness and what should change.

Some guiding questions give too much away. In the agent run, 3 of 15 replies were counted as leaks. Those questions were
rejected and replaced with a safe one. But some questions that passed the check still said too much. For `mentors-11`,
the question described the one-pass solution.

The question check should be improved so that a hint helps the student find the bug without telling them the solution.

## 3. One failure I could not fix

The tools-only run missed `mentors-09` and `mentors-10`. Both have a syntax error and a logic bug. Without a model,
nothing repairs the syntax, so the code cannot run and the logic is never tested. The agent found both, because the model
repaired the syntax first. So this is still a problem whenever the model is not available.

## 4. What I would try next

Brute-force solutions written by the model are only checked on the sample tests. They should also be tested on more edge
cases and compared with trusted solutions. The effect can be measured with the number of bugs found, false alarms and
running time.

## Results so far

| | Tools only | Agent | Hidden doubts |
|---|---|---|---|
| Entries | 19 | 15 | 10 |
| Bugs found | 14 of 16 | 13 of 13 | Pending |
| False alarms | 0 of 3 | 0 of 2 | Pending |
| Replies counted as leaks | 0 of 19 | 3 of 15 | Pending |
| Average time | 14.1 seconds | 42.3 seconds | Pending |

- The two runs used different entries, so the detection rates cannot be compared directly.
- Four agent entries used the fixed tool plan because of the Groq request limit.
- These results are from before `accept_brute` was added. The evaluation was not run again after that.
