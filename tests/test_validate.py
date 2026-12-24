from validator.validate import validate_network_config


def test_valid_network_config():
    errors = validate_network_config("configs/network.yml")
    assert errors == []


def test_invalid_vlan_and_subnet(tmp_path):
    bad_config = tmp_path / "bad.yml"
    bad_config.write_text(
        """
site: "BAD-SITE"
devices:
  - hostname: "sw-test-01"
    vendor: "huawei"
    vlans:
      - id: 5000
        name: "BAD_VLAN"
        subnet: "999.999.999.999/24"
    lags:
      - name: "Eth-Trunk1"
        mode: "lacp"
        members: []
""",
        encoding="utf-8",
    )
    errors = validate_network_config(str(bad_config))
    assert len(errors) >= 3
