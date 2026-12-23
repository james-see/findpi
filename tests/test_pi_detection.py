"""Tests for Raspberry Pi MAC address detection."""

from findpi.findpi import PI_OUI_PREFIXES, is_pi_mac


def test_is_pi_mac_true_for_all_known_prefixes():
    """Every registered OUI prefix should match a MAC starting with it."""
    for prefix in PI_OUI_PREFIXES:
        # Build a full MAC from the prefix + 3 random octets
        mac = f"{prefix}:11:22:33"
        assert is_pi_mac(mac), f"Expected {prefix} to match {mac}"


def test_is_pi_mac_case_insensitive():
    """Prefix matching should be case-insensitive."""
    assert is_pi_mac("B8:27:EB:11:22:33")
    assert is_pi_mac("DC:A6:32:11:22:33")
    assert is_pi_mac("E4:5F:01:11:22:33")


def test_is_pi_mac_false_for_non_pi():
    """Non-Raspberry Pi MACs should not match."""
    assert not is_pi_mac("00:11:22:33:44:55")
    assert not is_pi_mac("aa:bb:cc:dd:ee:ff")
    assert not is_pi_mac("12:34:56:78:90:ab")


def test_is_pi_mac_false_for_empty():
    """Empty or None input should return False."""
    assert not is_pi_mac("")
    assert not is_pi_mac(None)


def test_is_pi_mac_handles_ma_m_prefix():
    """28-bit MA-M prefix (f0:40:af:9) should match correctly."""
    assert is_pi_mac("f0:40:af:90:11:22")
    assert is_pi_mac("f0:40:af:9f:aa:bb")
    # A different 28-bit block should NOT match
    assert not is_pi_mac("f0:40:af:80:11:22")


def test_is_pi_mac_handles_ma_s_prefix():
    """36-bit MA-S prefix (8c:1f:64:34:a) should match correctly."""
    assert is_pi_mac("8c:1f:64:34:a0:11:22")
    assert is_pi_mac("8c:1f:64:34:af:aa:bb")
    # A different 36-bit block should NOT match
    assert not is_pi_mac("8c:1f:64:34:b0:11:22")


def test_oui_prefix_count():
    """Sanity check: we should have all 10 registered prefixes."""
    assert len(PI_OUI_PREFIXES) == 10
