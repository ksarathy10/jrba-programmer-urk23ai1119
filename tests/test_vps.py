import pytest
import vps

# ALGORITHMS tests
import csv


from algorithms import (binary_search, build_graph, find_duplicates, merge_sort,
                        shortest_route, top_k_heaviest)


# AI-assisted (ChatGPT Codex)
def test_search_boundaries():
    values = [3, 8, 15, 21, 34, 55]
    assert [binary_search(values, x) for x in values] == list(range(6))
    assert binary_search(values, 4) == binary_search([], 5) == -1


def test_merge_copy_and_stability():
    values = [42, 7, 19, 7, 3, 25]
    assert merge_sort(values) == [3, 7, 7, 19, 25, 42]
    assert values == [42, 7, 19, 7, 3, 25]
    rows = [("VPS1003", "Karur"), ("VPS1001", "Madurai"),
            ("VPS1002", "Thanjavur"), ("VPS1011", "Madurai"),
            ("VPS1005", "Kumbakonam")]
    assert merge_sort(rows, key=lambda r: r[1]) == [rows[i] for i in (0, 4, 1, 3, 2)]
    for small in ([], [1]):
        assert merge_sort(small) == small and merge_sort(small) is not small


def test_duplicates():
    ids = ["VPS1002", "VPS1005", "VPS1002", "VPS1009", "VPS1005", "VPS1002", "VPS1001"]
    assert find_duplicates(ids) == ["VPS1002", "VPS1005"]
    assert find_duplicates([]) == []


def test_weight_order():
    parcels = [("VPS1001", 2.5), ("VPS1002", 0.8), ("VPS1003", 12),
               ("VPS1005", 4.2), ("VPS1008", 6.75), ("VPS1011", 9.1),
               ("VPS1012", 18.4), ("VPS1014", 2), ("VPS1016", 5), ("VPS1013", 12)]
    assert top_k_heaviest(parcels, 3) == ["VPS1012", "VPS1003", "VPS1013"]
    assert top_k_heaviest(parcels, 0) == top_k_heaviest(parcels, -1) == []
    assert top_k_heaviest(parcels[:2], 5) == ["VPS1001", "VPS1002"]


# AI-assisted (ChatGPT Codex)
@pytest.fixture
def graph():
    with open("data/roads.csv", newline="") as roads:
        rows = csv.reader(roads)
        next(rows)
        return build_graph([(a, b, int(km)) for a, b, km in rows])


@pytest.mark.parametrize("km,path", [
    (165, "Tiruchirappalli Dindigul Madurai"),
    (98, "Tiruchirappalli Thanjavur Kumbakonam"),
    (178, "Karur Tiruchirappalli Thanjavur Kumbakonam"),
    (260, "Madurai Dindigul Tiruchirappalli Perambalur Ariyalur"),
    (0, "Madurai"),
])
def test_routes(graph, km, path):
    towns = path.split()
    assert shortest_route(graph, towns[0], towns[-1]) == (km, towns)


def test_disconnected_and_unknown(graph):
    assert shortest_route(graph, "Tiruchirappalli", "Rameswaram") == (None, [])
    with pytest.raises(ValueError, match="^Unknown town: Trichy$"):
        shortest_route(graph, "Trichy", "Madurai")


# MODELS tests
from models import (ExpressParcel, FragileParcel, Hub, InvalidStatusError,
                    StandardParcel, make_parcel)


# AI-assisted (ChatGPT Codex)
@pytest.mark.parametrize("service,weight,kind,kg,price", [
    ("standard", 2.5, StandardParcel, 3, 100),
    (" EXPRESS ", 0.8, ExpressParcel, 1, 90),
    ("fragile", 12, FragileParcel, 12, 305),
    ("standard", 30, StandardParcel, 30, 640),
    ("fragile", 0.4, FragileParcel, 1, 85),
])
def test_pricing(service, weight, kind, kg, price):
    p = make_parcel("VPS1001", " A ", " Madurai ", weight, service)
    assert type(p) is kind
    assert p.billable_kg() == kg
    assert p.charge() == price
    assert p.to_dict() == {
        "parcel_id": "VPS1001", "sender": "A", "destination": "Madurai",
        "weight_kg": weight, "service": service.strip().lower(), "charge": price,
    }


def test_fragile_reuses_standard_price(monkeypatch):
    assert issubclass(FragileParcel, StandardParcel)
    monkeypatch.setattr(StandardParcel, "charge", lambda self: 123)
    assert FragileParcel("VPS1003", "A", "B", 12).charge() == 148


# AI-assisted (ChatGPT Codex)
@pytest.mark.parametrize("weight", [0, 30.5, -2, True, False, "5", None,
                                    float("nan"), float("inf")])
def test_invalid_weight(weight):
    with pytest.raises(ValueError, match="Weight"):
        StandardParcel("VPS1001", "A", "B", weight)


@pytest.mark.parametrize("bad_id", ["VPS12", "VPS12345", "vps1234", "VPS12AB", None])
def test_invalid_id(bad_id):
    with pytest.raises(ValueError, match="Parcel ID"):
        StandardParcel(bad_id, "A", "B", 1)


def test_missing_fields_and_unknown_service():
    for sender, destination in [("  ", "B"), ("A", ""), ("A", None)]:
        with pytest.raises(ValueError):
            StandardParcel("VPS1001", sender, destination, 1)
    with pytest.raises(ValueError, match="^Unknown service: overnight$"):
        make_parcel("VPS1001", "A", "B", 1, "overnight")


# AI-assisted (ChatGPT Codex)
def test_delivery_history():
    p = StandardParcel("VPS1001", "A", "Madurai", 2.5)
    assert repr(p) == "StandardParcel('VPS1001', 'Madurai', 2.5 kg, BOOKED)"
    with pytest.raises(InvalidStatusError):
        p.mark_returned()
    for _ in range(3):
        p.advance()
    for change in (p.advance, p.mark_returned):
        with pytest.raises(InvalidStatusError):
            change()
    assert p.history == ["BOOKED", "IN_TRANSIT", "OUT_FOR_DELIVERY", "DELIVERED"]


@pytest.mark.parametrize("steps", [1, 2])
def test_returns(steps):
    p = ExpressParcel("VPS1002", "A", "B", 1)
    for _ in range(steps):
        p.advance()
    p.mark_returned()
    for change in (p.advance, p.mark_returned):
        with pytest.raises(InvalidStatusError):
            change()
    assert p.history == ["BOOKED", "IN_TRANSIT", "OUT_FOR_DELIVERY"][:steps+1] + ["RETURNED"]


# AI-assisted (ChatGPT Codex)
def test_hub():
    hub = Hub("Tiruchirappalli")
    assert len(hub) == hub.total_revenue() == 0
    a = StandardParcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5)
    b = ExpressParcel("VPS1002", "Kaveri Textiles", "Thanjavur", 0.8)
    c = FragileParcel("VPS1003", "Arul Pharma", "Karur", 12)
    for p in (a, b, c):
        hub.add(p)
    with pytest.raises(ValueError, match="^Duplicate parcel id: VPS1002$"):
        hub.add(StandardParcel("VPS1002", "A", "B", 2))
    assert hub.find("VPS9999") is None
    assert hub.find("VPS1002") is b
    assert list(hub) == [a, b, c] and len(hub) == 3
    assert hub.total_revenue() == 495
    b.advance()
    b.mark_returned()
    assert hub.total_revenue() == 405
    assert hub.count_by_status() == {"BOOKED": 2, "RETURNED": 1}
    d = StandardParcel("VPS1000", "D", "Madurai", 1)
    hub.add(d)
    assert hub.parcels_for("Madurai") == [a, d]
