import pytest
import desktop.chrome as mod

CASES = [
    ("win_hit_test", (1,)),
    ("win_fullscreen_relayout", (1,)),
    ("win_icon_theme", (1,)),
    ("win_scale_convert", (1,)),
    ("win_preview_cache", (1,)),
    ("win_state_lifecycle", (1,)),
    ("load_chrome", (1,)),
    ("build_chrome", (1,)),
    ("render_chrome", (1,)),
    ("validate_chrome", (1,)),
    ("metrics_chrome", (1,)),
    ("audit_chrome", (1,)),
    ("fallback_chrome", (1,)),
    ("determinism_chrome", (1,)),
    ("replay_chrome", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
