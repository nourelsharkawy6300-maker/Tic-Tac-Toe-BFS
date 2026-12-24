"""
Greedy Best-First Search Adapter
Owners: Mohamed Wael & Mohamed Gabr
Loads the original untouched 'Tic Tac Toe Greedy.py' file and exposes greedy_move()
for main.py, the web UI, and Benchmark without modifying the team file.
"""

from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

_RAW_PATH = Path(__file__).resolve().parent / "Tic Tac Toe Greedy.py"


def _load_team_module():
    loader = SourceFileLoader("team_greedy_raw", str(_RAW_PATH))
    spec = spec_from_loader(loader.name, loader)
    mod = module_from_spec(spec)
    loader.exec_module(mod)
    return mod


_team_greedy = _load_team_module()


def greedy_move(board, return_stats=False):
    """Run Mohamed Wael & Mohamed Gabr's Greedy Best-First Search and track evaluated nodes."""
    adapted = [" " if c in ("", " ", None) else c for c in board]

    winner, _ = _team_greedy.winner_line(adapted)
    if winner is not None or _team_greedy.is_full(adapted):
        return (None, {"nodes": 0, "depth": 0}) if return_stats else None

    nodes = 0
    orig_heuristic = _team_greedy.heuristic

    def counted_heuristic(b, me):
        nonlocal nodes
        nodes += 1
        val = orig_heuristic(b, me)
        # Guard: keep non-winning states > 0 so an immediate win (h=0) is never outranked
        if _team_greedy.winner_line(b)[0] != me and val <= 0:
            val = 1
        return val

    _team_greedy.heuristic = counted_heuristic
    try:
        move = _team_greedy.greedy_move(adapted, "O")
    finally:
        _team_greedy.heuristic = orig_heuristic

    if return_stats:
        return move, {"nodes": nodes, "depth": 1 if move is not None else 0}
    return move
