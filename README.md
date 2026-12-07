# COMP5330 Week 10: Parallel, distributed and NoSQL systems

**Team:** Nguyen Lam Tung, Jiayi Feng, Vu Huyen Tram, Phan Nguyen Tuan Anh and Pham Van Thanh.

- Lecture slides and presentation: Nguyen Lam Tung, Jiayi Feng and Vu Huyen Tram.
- Lab materials and presentation: Phan Nguyen Tuan Anh and Pham Van Thanh.

A small parcel marketplace is about to have a very busy sale, and you are helping its data find a home. You will follow orders across four simulated nodes, decide which rows should travel, find triangles and investigate stale reads before designing for a Vietnamese marketplace.

## What is here

- [HANDOUT.md](HANDOUT.md): student tasks, setup and submission.
- `starter/lab.py`: functions to complete.
- [answers.md](answers.md): your space for predictions and explanations.
- `tests/test_lab.py`: offline feedback, including edge cases.
- [solutions/KEY.md](solutions/KEY.md) and `solutions/lab.py`: reference answers to use after trying the exercises.

## Quick start

You need Python 3.9 or later and a terminal opened in the repository root, the folder containing this README. The exercises use the standard library and run offline, so there are no packages, servers or datasets to download. On Windows, you can use `py` in place of `python3` in every command.

```bash
python3 --version
python3 -m unittest discover -s tests -v
```

The tests initially report `NotImplementedError`, so complete one task at a time and rerun them to see your progress. The tests check the starter by default, and you can try the reference demonstration with `python3 solutions/lab.py`. To check the solution, set `LAB_SOLUTION=1` for the command on macOS/Linux, or use `$env:LAB_SOLUTION='1'` in PowerShell and run the command. Afterwards remove the variable with `unset LAB_SOLUTION` or `Remove-Item Env:LAB_SOLUTION`.

## Scope and attribution

The exercises follow the supplied Week 10 slides, especially slides 8-10, 13-21 and 26-34. We created the data and Python examples for this lab, and the simulated nodes, network costs and replica timeline give you a way to reason through the concepts. Real database performance and consistency guarantees depend on the system and its configuration. The handout links to the source for the Vietnam context.
