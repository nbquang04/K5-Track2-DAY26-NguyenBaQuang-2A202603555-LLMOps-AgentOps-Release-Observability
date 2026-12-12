from lab.canary import StickyRouter


def test_ramp_only_changes_assignments_for_new_sessions():
    router = StickyRouter()
    assert router.assign("open-ticket") == "stable"
    router.set_percent(100)
    assert router.assign("open-ticket") == "stable"
    assert router.assign("new-ticket") == "canary"
    router.end_session("open-ticket")
    assert router.assign("open-ticket") == "canary"


def test_abort_lists_open_canary_sessions_and_routes_new_sessions_to_stable():
    router = StickyRouter()
    router.set_percent(100)
    for session in ("c", "a", "b"):
        assert router.assign(session) == "canary"
    router.end_session("b")
    assert router.abort() == ["a", "c"]
    assert router.canary_percent == 0
    router.set_percent(100)
    assert router.assign("a") == "canary"
    assert router.assign("d") == "stable"
