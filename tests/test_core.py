from szl_carbon_pnl.core import gpu_block


def test_gpu_block_math():
    b = gpu_block(10, "h100", 0.8, "us")
    # kWh = 10 * 0.8 * 700 * 1.1 / 1000 = 6.16
    assert b["kwh"] == 6.16
    # kgCO2e = 6.16 * 0.37 = 2.2792
    assert b["kgco2e"] == 2.2792


def test_receipt_carries_constants():
    b = gpu_block(1, "b200", 1.0, "eu")
    assert b["constants_used"]["tdp_watts"] == 1000.0
    assert b["constants_used"]["grid_factor_kgco2e_per_kwh"] == 0.25
    assert b["estimate"] is True
    assert "provenance" in b["constants_used"]


def test_zero_hours_zero_carbon():
    assert gpu_block(0, "h100", 1.0, "us")["kgco2e"] == 0.0


def test_bad_utilization_rejected():
    import pytest
    with pytest.raises(ValueError):
        gpu_block(1, "h100", 1.5, "us")
