"""The travelling company: faces that appear in the scripted tales."""
import sys
import yule  # noqa: F401  registers everything before it
import monsters as M

NEW_HU = {}
NEW = {}
NEW_NPC = {
    "kid": dict(style="none", outfit="coat", c1=(48, (0.5, 0.92), 0.16), c2=(200, (0.4, 0.8), 0.12), glow=200, trim="c2", skirt="c1", strap="leather", sex="f", fhair="twin", bare=True, hair=(25, (0.36, 0.8), 0.15)),
    "thief": dict(style="none", outfit="tunic", c1=(285, (0.2, 0.5), 0.09), c2=(20, (0.45, 0.85), 0.17), glow=20, hat="hood", trim="c2", strap="leather", sex="f", bare=True, hair=(330, (0.4, 0.85), 0.15)),
    "lightkeeper": dict(style="none", outfit="coat", c1=(95, (0.5, 0.9), 0.15), c2=(240, (0.26, 0.6), 0.1), glow=90, hat="hood", trim="c2", skirt="c1", strap="leather", sex="f", bare=True, hair=(260, (0.6, 0.97), 0.01)),
    "conductor": dict(style="none", outfit="coat", c1=(255, (0.22, 0.56), 0.12), c2=(85, (0.55, 0.95), 0.13), glow=85, hat="cap", trim="c2", skirt="c1", strap="leather", sex="m", bare=True, hair=(60, (0.5, 0.92), 0.02)),
    "duchess": dict(style="none", outfit="robe", c1=(345, (0.3, 0.72), 0.17), c2=(90, (0.6, 0.98), 0.1), glow=345, trim="c2", skirt="c1", strap="leather", sex="f", fhair="tail", bare=True, hair=(80, (0.7, 1.0), 0.02)),
    "chef": dict(style="none", outfit="coat", c1=(80, (0.68, 1.0), 0.01), c2=(25, (0.4, 0.78), 0.16), glow=60, hat="cap", trim="c2", skirt="c1", strap="leather", sex="m", bare=True, hair=(40, (0.24, 0.6), 0.07)),
    "pilot": dict(style="none", outfit="tunic", c1=(50, (0.34, 0.72), 0.12), c2=(215, (0.55, 0.95), 0.08), glow=200, hat="goggles", trim="c2", strap="leather", sex="m", bare=True, hair=(75, (0.5, 0.92), 0.12)),
    "magistrate": dict(style="none", outfit="robe", c1=(20, (0.2, 0.5), 0.1), c2=(85, (0.66, 0.99), 0.04), glow=85, hat="mitre", trim="gold", skirt="c1", strap="leather", sex="m", bare=True, hair=(270, (0.68, 1.0), 0.005)),
    "ghostlady": dict(style="none", outfit="robe", c1=(200, (0.5, 0.92), 0.06), c2=(180, (0.7, 1.0), 0.05), glow=190, trim="c2", skirt="c1", strap="leather", sex="f", fhair="long", bare=True, hair=(200, (0.72, 1.0), 0.03)),
    "ghostlord": dict(style="none", outfit="coat", c1=(210, (0.45, 0.88), 0.07), c2=(190, (0.7, 1.0), 0.05), glow=190, hat="cap", trim="c2", skirt="c1", strap="leather", sex="m", bare=True, hair=(200, (0.72, 1.0), 0.03)),
    "guard": dict(style="none", outfit="plate", c1=(240, (0.3, 0.7), 0.08), c2=(20, (0.45, 0.85), 0.17), glow=85, hat="fullhelm", trim="c2", strap="leather", sex="m", bare=True, hair=(50, (0.3, 0.66), 0.06)),
    "kzero": dict(style="none", outfit="robe", c1=(230, (0.66, 1.0), 0.02), c2=(200, (0.55, 0.95), 0.13), glow=200, hat="halo", trim="c2", skirt="c1", strap="leather", sex="f", fhair="bob", bare=True, hair=(210, (0.6, 0.98), 0.09)),
    "oldhand": dict(style="none", outfit="tunic", c1=(35, (0.3, 0.62), 0.08), c2=(130, (0.4, 0.78), 0.1), glow=60, hat="bandana", trim="c2", strap="leather", sex="m", bare=True, hair=(270, (0.55, 0.95), 0.01)),
    "kid2": dict(style="none", outfit="tunic", c1=(150, (0.42, 0.82), 0.13), c2=(60, (0.5, 0.9), 0.12), glow=150, trim="c2", strap="leather", sex="m", bare=True, hair=(75, (0.6, 0.98), 0.12)),
    "kid3": dict(style="none", outfit="coat", c1=(280, (0.5, 0.9), 0.12), c2=(340, (0.5, 0.9), 0.14), glow=300, trim="c2", skirt="c1", strap="leather", sex="f", fhair="bob", bare=True, hair=(40, (0.2, 0.55), 0.06)),
    # The Thirteenth Passenger
    "vesper": dict(style="none", outfit="coat", c1=(285, (0.2, 0.52), 0.11), c2=(85, (0.66, 1.0), 0.13), glow=85, trim="c2", skirt="c1", strap="leather", sex="f", fhair="long", bare=True, hair=(290, (0.16, 0.5), 0.12)),
    "vesper2": dict(style="none", outfit="robe", c1=(95, (0.62, 1.0), 0.09), c2=(300, (0.34, 0.78), 0.17), glow=95, hat="halo", trim="c2", skirt="c1", strap="leather", sex="f", fhair="long", bare=True, hair=(300, (0.4, 0.9), 0.17)),
    "purser": dict(style="none", outfit="coat", c1=(160, (0.24, 0.58), 0.06), c2=(80, (0.5, 0.95), 0.12), glow=25, hat="fullhelm", trim="c2", skirt="c1", strap="leather", sex="m", bare=True, hair=(80, (0.5, 0.9), 0.1)),
    "hollow": dict(style="none", outfit="robe", c1=(310, (0.1, 0.42), 0.14), c2=(20, (0.5, 0.95), 0.18), glow=30, hat="halo", trim="c2", skirt="c1", strap="leather", sex="f", fhair="long", bare=True, hair=(30, (0.56, 0.98), 0.17)),
}
M.NPCS.update(NEW_NPC)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        M.preview(sys.argv[2], sys.argv[3:])
    else:
        M.main(sys.argv[1:] or [*NEW_NPC])
