# Tic-Tac-Toe AI — Project Changelog

A Tic-Tac-Toe game where you play against an AI that uses the **Minimax**
algorithm (with **Alpha-Beta pruning**). It exists in two forms that share the
exact same AI logic:

| File | Version | Run with |
|------|---------|----------|
| `tic_tac_toe_ai.py` | Console (Python) | `python tic_tac_toe_ai.py` |
| `index.html` | Web (vanilla HTML/JS) | open in a browser, or `python -m http.server 8000` → http://localhost:8000 |

You are **X**, the AI is **O**. The AI plays perfectly, so it is **unbeatable** —
the best you can do is draw.

---

## What changed (in order)

### 1. Console game created
- `tic_tac_toe_ai.py` — Tic-Tac-Toe vs an AI.
- Implemented **Minimax + Alpha-Beta pruning** (recursion, backtracking, game-tree search).
- Had **three difficulty levels**: Easy (random), Medium (depth-limited), Hard (full minimax).
- Asked the player who goes first.

### 2. Web version added
- Built a browser UI for the same game.
- **First attempt used React + Babel via CDN** — this broke with a black screen:
  the in-browser Babel transformer compiled the JSX into an `import` statement that
  a plain `<script>` tag cannot run (`Cannot use import statement outside a module`).
- **Fix:** rewrote `index.html` in **plain vanilla JavaScript** — no React, no Babel,
  no CDN. It now works fully offline with zero dependencies.

### 3. UI simplified
- Stripped the web UI down to the essentials: title, status line, the 3×3 board,
  and a **New Game** button.

### 4. Single mode only
- **Removed the difficulty levels** from both versions.
- The AI now **always plays the perfect, unbeatable minimax move** — it tries its
  hardest every game.

### 5. Move-scoring system added  ← newest
- After **every move you make**, the move is graded and you earn/lose points,
  with a **running total** shown on screen (web) and in the console (Python).

---

## Move-scoring system (detail)

When you make a move, the game runs minimax to score **every move you could have
played** (assuming the AI replies perfectly), then ranks your actual choice.
Because you are the minimising player, a **lower** minimax score is **better** for you.

| Verdict | Points | When |
|---------|:------:|------|
| **Excellent** | **+3** | Best move **and it mattered** — a worse choice would have let the AI win (e.g. you blocked a threat or took a win). |
| **Good** | **+1** | Best move, but in a calm position where several moves were equally fine. |
| **Bad** | **−1** | You downgraded your outcome (a draw was available, now the AI can win), but it wasn't the single worst move. |
| **Worst** | **−2** | The literal worst move — it hands the AI the fastest win. |

**How it's decided (per move):**
1. Score every legal move with minimax → get `best` (lowest) and `worst` (highest).
2. Put each score in an outcome *bucket*: win / draw / loss (from your perspective).
3. If your move equals `best`: it's **Excellent** when a worse option would have
   dropped you to a losing outcome, otherwise **Good**.
4. If your move is worse than `best`: it's **Worst** when it's the single worst
   option, otherwise **Bad**.

The grading logic is verified — blocking a threat and taking a win both score
**Excellent +3**, while ignoring a threat or missing a win score **Worst −2**.

---

## Algorithm & data-structure concepts

| Concept | Where |
|---------|-------|
| Game-tree search | `minimax()` |
| Recursion + backtracking | `minimax()` (make move → recurse → undo) |
| Alpha-Beta pruning | `alpha` / `beta` + early `break` |
| 1-D array as a 2-D grid | the 9-cell `board` |
| Precomputed lookup | `WIN_LINES` (the 8 winning triples) |

---

## How to run

**Console (Python):**
```bash
python tic_tac_toe_ai.py
```

**Web:**
```bash
python -m http.server 8000
# then open http://localhost:8000
```
…or just double-click `index.html` (it works over `file://` too — no dependencies).
