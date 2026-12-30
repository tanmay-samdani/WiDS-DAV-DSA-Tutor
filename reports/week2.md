# Week 2 Report: Tanmay Samdani (tanmay-samdani)

Roll number: 25B0307
Project: DSA Tutor

**How AI was used:** Claude Code wrote the code for Tasks 1 to 6 and the first version of the bug-set entries, and helped
with testing and debugging. The text of this report and the bug-set descriptions and questions were written with help
from ChatGPT and Claude Code, using the real test results.

**Still to be confirmed by me:**
- which parts of the code I have reviewed myself
- that the answers below match my own experience and understanding

## Setup
- Laptop OS (and WSL or Colab?): macOS on an Intel laptop with 8 GB RAM, Python 3.12.7. No WSL or Colab.
- Ollama model I used: none. The agent used `openai/gpt-oss-120b` through Groq.

## Task 1: Running code safely
1. What I tried first:

   The first approach was to run Python and C++ programs separately and check whether they compiled and ran properly.
   Time and memory limits were added so that a program could not run forever.
2. What went wrong or confused me:

   The memory limit caused problems on macOS. Even a simple Python program failed because of how macOS counts the memory
   of a process.
3. What I did about it (docs, a friend, AI):

   With Claude Code, the limit was changed to allow for the memory the process already uses. The sandbox was tested
   again, and all 15 mandatory tests passed.
4. One thing I understand now:

   A program that runs successfully can still give a wrong answer. The sandbox only checks that the program runs. Whether
   the answer is right has to be checked separately.

## Task 2: The bug set
1. What I tried first:

   Four entries were made: merge intervals, count islands, shortest path and sliding window maximum. Three have logic
   bugs and one is correct.
2. What went wrong or confused me:

   The first count-islands example failed a sample test. That made the bug too obvious for a "fails a hidden test" entry.
3. What I did about it (docs, a friend, AI):

   With Claude Code, the example was changed so that the error comes from one wrong boundary check. All four entries were
   then checked with the validator.
4. One thing I understand now:

   Passing the samples does not mean a solution is correct. Edge cases matter, and a debugging tool should also be tested
   on correct code.

## Task 3: The stress tester
1. What I tried first:

   Random inputs were generated, and the output of the submitted code was compared with a brute-force solution.
2. What went wrong or confused me:

   Small random inputs did not find the shortest-path bug, because it only appears with large numbers.
3. What I did about it (docs, a friend, AI):

   With Claude Code, a test with large values was added, and it found the bug on its first try. Failing inputs are also
   made smaller so that they are easier to understand. Later, `accept_brute` was added for problems that have no
   brute-force solution.
4. One thing I understand now:

   Random testing is not always enough. Testing large values and shrinking the failing input make debugging easier. A
   brute-force solution written by a model can be wrong even if it passes the samples.

## Task 4: The speed checker
1. What I tried first:

   Programs were run with different input sizes and timed, to see how fast the running time grows.
2. What went wrong or confused me:

   The times were not always the same, and slow programs timed out on larger inputs.
3. What I did about it (docs, a friend, AI):

   Each size is timed three times and the fastest run is kept. The slope on a log-log scale is used to estimate the
   growth. If a size does not finish in time, the program is marked too slow.
4. One thing I understand now:

   Timing can help tell fast and slow solutions apart. But it depends on the laptop and the input sizes, so it cannot
   prove the exact time complexity.

## Task 5: The tutor's brain
1. What I tried first:

   The language model was connected to the tools so that it could choose which checks to run for a student's doubt.
2. What went wrong or confused me:

   Sometimes the model said a bug had been found before any tool had shown it. Groq also gave empty replies and reached
   its request limit.
3. What I did about it (docs, a friend, AI):

   The evidence rule from the course instructions rejects claims that no tool supports. With Claude Code, empty replies
   and API errors were handled, so the tutor continues with a fixed tool plan. A check on the guiding question was also
   added.
4. One thing I understand now:

   A model's explanation should not be trusted without evidence. The tutor should use real results from running the code,
   and guide the student without giving the answer.

## Task 6: Measuring the tutor
1. What I tried first:

   The tutor was tested on the bug set in two ways: tools only, and the agent with the model.
2. What went wrong or confused me:

   Tools only missed two entries that had syntax errors. Some of the agent's questions gave too much away, and four
   entries got no model reply because of the Groq request limit.
3. What I did about it (docs, a friend, AI):

   With Claude Code, syntax repair using the model was added, and the agent run then found both of those entries. The
   question check rejected three questions, but some that passed still said too much.
4. One thing I understand now:

   A bug should count as found only when there is proof. False alarms, response time and the quality of the hints also
   matter, not only the number of bugs found.

## Evaluation results

| Metric | Tools only | Agent |
|---|---|---|
| Entries tested | 19 | 15 |
| Bugs found | 14 of 16 | 13 of 13 |
| False alarms | 0 of 3 | 0 of 2 |
| Replies counted as leaks | 0 of 19 | 3 of 15 |
| Average time | 14.1 seconds | 42.3 seconds |

- The agent was tested on a smaller official sample, so the two detection rates cannot be compared directly. On the same
  15 entries, tools only found 11 of 13.
- Four agent entries used the fixed tool plan because of the Groq limit.
- These results are from before `accept_brute` was added. The evaluation was not run again after that.

## Testing summary

| Tests | Result |
|---|---|
| Week 1 mandatory | 40 of 40 passed |
| Week 2 mandatory | 83 of 83 passed |
| Midterm Part 1 | 8 of 8 passed |
| Total mandatory | 131 of 131 passed |
| Completed optional | 23 of 23 passed |
| Bug-set validator | "All good." |

Eleven tests for optional functions that were not written were not run in the final check.

## Limitations and next steps
- Without a model, the tutor cannot repair syntax errors or write a missing brute-force solution.
- Some guiding questions still give away more than they should.
- Useful next steps are a better question check and stricter testing of brute-force solutions written by the model.
