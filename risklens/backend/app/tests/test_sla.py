from app.modules.sla.service import SLA_WINDOWS_MINUTES


def test_p0_has_tightest_sla_window():
    assert SLA_WINDOWS_MINUTES["P0"] < SLA_WINDOWS_MINUTES["P1"] < SLA_WINDOWS_MINUTES["P2"]
