# Medical AI Preparation

My 12-week Python, ML and medical imaging practice repository in preparation for a BSc project.

## Progress

### **Done** Week 1 — Python foundations
- **Days 1–3:** collections, comprehensions, functions, type hints, docstrings
- **Day 4:** file I/O — CSV, JSON, `pathlib`, sorting slice files numerically
- **Day 5:** exceptions, input validation, simple `assert`-based tests
- **Day 6:** mini-project — scan series report (see below)

### **In progress** Week 2 — OOP, modules, Git, algorithms

## Mini-project: scan series report (W1/d6)

Reads metadata of CT/MRI series from a CSV file, where each series 
has a list of slice z-positions (mm), and produces a JSON report:

- skips damaged series (unparseable positions or fewer than 2 slices)
- checks whether slice spacing is uniform
- computes slice count, spacing and scan depth in mm
- counts series per patient