import ipaddress
import sys
from pathlib import Path
import yaml


def validate_network_config(config_path: str) -> list[str]:
    """Proverava YAML mrežnu konfiguraciju i vraća listu grešaka."""
    errors = []
    path = Path(config_path)

    if not path.exists():
        return [f"Fajl nije pronađen: {config_path}"]

    with path.open("r", encoding="utf-8") as f:
        try:
            data = yaml.safe_load(f)
        except yaml.YAMLError as e:
            return [f"Neispravna YAML sintaksa: {e}"]

    if not isinstance(data, dict) or "devices" not in data:
        return ["Nedostaje obavezna sekcija 'devices' u konfiguraciji."]

    seen_hostnames = set()

    for device in data["devices"]:
        hostname = device.get("hostname")
        if not hostname:
            errors.append("Pronađen uređaj bez polja 'hostname'.")
            continue

        if hostname in seen_hostnames:
            errors.append(f"[{hostname}] Dupli hostname!")
        seen_hostnames.add(hostname)

        # Provera VLAN-ova
        seen_vlans = set()
        for vlan in device.get("vlans", []):
            vlan_id = vlan.get("id")
            if not isinstance(vlan_id, int) or not (1 <= vlan_id <= 4094):
                errors.append(f"[{hostname}] Neispravan VLAN ID: {vlan_id} (dozvoljeno 1-4094).")
            elif vlan_id in seen_vlans:
                errors.append(f"[{hostname}] Dupli VLAN ID: {vlan_id}.")
            else:
                seen_vlans.add(vlan_id)

            subnet = vlan.get("subnet")
            if subnet:
                try:
                    ipaddress.ip_network(subnet, strict=True)
                except ValueError:
                    errors.append(f"[{hostname}] Neispravan subnet '{subnet}' na VLAN {vlan_id}.")

        # Provera LAG/LACP interfejsa
        for lag in device.get("lags", []):
            lag_name = lag.get("name", "unnamed-lag")
            members = lag.get("members", [])
            if not members:
                errors.append(f"[{hostname}] LAG '{lag_name}' nema nijedan member port.")
            if lag.get("mode") not in ("lacp", "static"):
                errors.append(f"[{hostname}] LAG '{lag_name}' ima nepoznat mode: {lag.get('mode')}.")

    return errors


if __name__ == "__main__":
    config_file = sys.argv[1] if len(sys.argv) > 1 else "configs/network.yml"
    found_errors = validate_network_config(config_file)

    if found_errors:
        print("VALIDATION FAILED:")
        for err in found_errors:
            print(f"  - {err}")
        sys.exit(1)

    print(f"VALIDATION PASSED: {config_file} je ispravan.")
