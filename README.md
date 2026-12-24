# Tic-Tac-Toe | AI Search Algorithms Lab

Interactive Tic-Tac-Toe workbench comparing classical AI search algorithms with live telemetry (response time, explored nodes, search depth, and peak RAM via `tracemalloc`) and fair same-board benchmarking.

## Run the Project (Zero External Dependencies)

    python main.py

Starts a local Python `ThreadingHTTPServer` and opens the web interface automatically. Each algorithm file (`BFS.py`, `DFS.py`, `IDS.py`, `Tic tac toe DLS`, `Tic Tac Toe Greedy.py`) and `problem.py` can also run standalone.

## Run Automated Tests

    python test_project.py

## Team & Roles

| Role / Algorithm | File | Team Member(s) | Data Structure / Scope | Time | Space | Optimal |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Web GUI & Server (Bonus)** | `main.py`, `web/` | Nour | Local HTTP API, Benchmark, 1v1 & AI vs AI | — | — | — |
| **Problem Setup** | `problem.py` | Elgohary | `is_goal`, `get_neighbors`, `construct_path` | — | — | — |
| **BFS** | `BFS.py` | Mariam Kamal | Queue (`deque`) | O(b^d) | O(b^d) | Yes |
| **DFS** | `DFS.py` | Malak Elshaikh | Recursion / Stack | O(b^m) | O(b*m) | Full Tree |
| **DLS** | `DLS.py` (`Tic tac toe DLS`) | Mariam Zaki | Depth-Limited Search | O(b^l) | O(b*l) | No |
| **IDS** | `IDS.py` | Nour & Elgohary | Repeated DLS | O(b^d) | O(b*d) | Yes |
| **Greedy** | `Greedy.py` (`Tic Tac Toe Greedy.py`) | Mohamed Wael & Mohamed Gabr | Heuristic h(n) | O(b^m) | O(b*m) | No |
