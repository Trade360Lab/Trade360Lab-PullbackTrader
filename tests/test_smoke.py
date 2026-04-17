from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pullback_trader.app import PullbackTraderRuntime, main


def test_runtime_module_exposes_entrypoint() -> None:
    assert callable(main)
    assert PullbackTraderRuntime.__name__ == "PullbackTraderRuntime"
