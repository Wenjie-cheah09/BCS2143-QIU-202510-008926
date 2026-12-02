# T00 · Answers

**Name:Cheah Wen Jie
**Student ID:QIU-202510-008926
**Course code:BCS2143

## Question 1 · Environment check

```text
Python 3.14.10  (C:\Users\User\OneDrive\Documents\AI\BCS2044_BCS2143_BME4123_AI_1126\.venv\Scripts\python.exe)
  numpy       2.5.5
  pandas      3.1.2
  matplotlib  3.11.2
  seaborn     0.13.2
  sklearn     1.9.1
  dotenv      installed

AI laboratory environment is ready.
```

## Question 2 · Check results

```text
PASS  percept=('A', 'Dirty')  expected='Suck'  got='Suck'
PASS  percept=('A', 'Clean')  expected='Right'  got='Right'
PASS  percept=('B', 'Dirty')  expected='Suck'  got='Suck'
PASS  percept=('B', 'Clean')  expected='Left'  got='Left'

4 of 4 checks passed.
```

## Question 3 · Explain it

1. Why is this a simple reflex agent and not a model-based agent?

   
This is a simple reflex agent because it makes decisions based only on its current location and the status of the current square. It does not remember previous actions or store information about the environment.


2. A situation where the agent behaves badly, and the extra information that would fix it:

   
The agent may keep moving between square A and square B even when both squares are already clean. It needs to remember the condition of both squares to know when the cleaning task is completed.


---

## AI use declaration

Tick one and describe briefly. Be honest: using AI is allowed, hiding it is not.

- [ ] I did not use any AI tool for this tutorial.
- [x] I used GitHub Copilot or another AI tool, as described below.

| Question | Tool | What I asked or accepted | What I changed or checked myself |
|---|---|---|---|
| Setup | ChatGPT | Asked for help setting up Python 3.14 and the virtual environment. | Ran the commands and checked the environment. |
| Q2 | ChatGPT | Asked for help understanding and implementing the reflex agent. | Corrected the code indentation and tested all four cases. |
| Q3 | ChatGPT | Asked for explanations of simple reflex agents and their limitations. | Reviewed and edited the answers to understand the concepts. |