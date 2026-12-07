# COMP5330 Week 10: Parallel, distributed and NoSQL systems

**Team:** Nguyen Lam Tung, Jiayi Feng, Vu Huyen Tram and Phan Nguyen Tuan Anh. Lab design: Phan Nguyen Tuan Anh and Nguyen Lam Tung.

A small parcel marketplace is about to have a very busy sale. Follow its data across four pretend nodes, decide which rows travel, find triangles, and investigate stale reads. The final challenge asks you to design for a Vietnamese marketplace.

## What is here

- [HANDOUT.md](HANDOUT.md): student tasks, setup and submission.
- `starter/lab.py`: functions to complete.
- [answers.md](answers.md): your space for predictions and explanations.
- `tests/test_lab.py`: offline feedback, including edge cases.
- [Lecture slides](context/slides.pdf): the slides used in this lab.
- [solutions/KEY.md](solutions/KEY.md) and `solutions/lab.py`: reference answers to use after trying the exercises.

## Quick start

Requires Python 3.9 or later, with no packages, servers, internet or data download. Open a terminal in the repository root, the folder containing this README. On Windows, `py` may replace `python3` in every command.

```bash
python3 --version
python3 -m unittest discover -s tests -v
```

Tests initially report `NotImplementedError`. Complete one task at a time and rerun them. To try the reference demonstration, use `python3 solutions/lab.py`. The tests check the starter by default. To check the solution, set `LAB_SOLUTION=1` for the command on macOS/Linux, or use `$env:LAB_SOLUTION='1'` in PowerShell and run the command. Afterwards remove the variable with `unset LAB_SOLUTION` or `Remove-Item Env:LAB_SOLUTION`.

## Scope and attribution

Exercises follow the supplied Week 10 slide deck, especially slides 8–10, 13–21 and 26–34. Data is invented for teaching. The nodes, network cost and replica timeline are simulations. They do not benchmark a database or reproduce a particular product's consistency guarantees. Python code and examples were created for this lab. The Vietnam context and its source are linked in the handout.
