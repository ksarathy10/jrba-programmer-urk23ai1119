import pytest
import algorithms
import billing
import models
import vps


def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2


def test_standard_parcel_charge():
    p = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    assert p.charge() == 100


def test_round_up_kg_rounds_up():
    assert billing.round_up_kg(2.3) == 3


def test_summary_command(capsys):
    assert vps.main(["summary", "data/bookings.csv"]) == 0
    assert "Valid bookings: 11" in capsys.readouterr().out


# ---- my own tests below ----


# AI-assisted (ChatGPT Codex)
def test_weight_boundaries():
    assert billing.round_up_kg(0.2) == 1
    assert billing.round_up_kg(4) == 4
    assert billing.round_up_kg(4.01) == 5


# AI-assisted (ChatGPT Codex)
def test_larger_weight():
    assert billing.chargeable_weight(2, 40, 30, 20) == 5
    assert billing.chargeable_weight(7.2, 10, 10, 10) == 8


# AI-assisted (ChatGPT Codex)
def test_legacy_amounts():
    assert billing.parse_amount("Rs 1,250") == 1250
    assert billing.parse_amount(" 980 ") == 980
    with pytest.raises(ValueError):
        billing.parse_amount("Rs abc")


# AI-assisted (ChatGPT Codex)
def test_discount_boundaries():
    amounts = [4999, 5000, 19999, 20000]
    assert [billing.discount_percent(n) for n in amounts] == [0, 5, 5, 10]


# AI-assisted (ChatGPT Codex)
def test_independent_invoices():
    first = billing.add_line("Parcel VPS1001", 100)
    second = billing.add_line("Parcel VPS1002", 90)
    assert second == [{"description": "Parcel VPS1002", "amount": 90}]
    assert billing.add_line("Extra", 10, first) is first
    assert len(first) == 2 and len(second) == 1


# AI-assisted (ChatGPT Codex)
def test_invoice_totals():
    lines = [{"amount": 3000}, {"amount": 2500}]
    assert billing.invoice_total(lines) == {
        "subtotal": 5500, "discount": 275, "gst": 940, "total": 6165,
    }
    assert billing.invoice_total([{"amount": 4000}])["total"] == 4720
    assert billing.invoice_total([]) == {
        "subtotal": 0, "discount": 0, "gst": 0, "total": 0,
    }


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


# CLI tests
import json



BOOKINGS = "data/bookings.csv"


# AI-assisted (ChatGPT Codex)
def test_official_bookings():
    hub, rejected = vps.load_bookings(BOOKINGS)
    assert len(hub) == 11
    assert [row["line"] for row in rejected] == [5, 9, 10, 12, 13, 18, 20]
    assert all(row["reason"] for row in rejected)
    assert rejected[1]["reason"] == "Duplicate parcel id: VPS1002"
    assert rejected[3]["reason"] == "Unknown service: overnight"
    assert hub.find("VPS1003").sender == "Arul Pharma"
    assert hub.find("VPS1011").weight_kg == 9.1


# AI-assisted (ChatGPT Codex)
def test_custom_bookings(tmp_path):
    source = tmp_path / "input.csv"
    source.write_text(
        'parcel_id,sender,destination,weight_kg,service\n'
        'VPS0001,A,B,heavy,express\n\n'
        ' VPS0001 ," A, Ltd ", B , 1 , STANDARD \n'
        'VPS0002,A,B,1,express,extra\n'
        'VPS0003,A,B,2,fragile\n', encoding="utf-8")
    hub, rejected = vps.load_bookings(source)
    assert [row["line"] for row in rejected] == [2, 5]
    assert [p.parcel_id for p in hub] == ["VPS0001", "VPS0003"]
    assert hub.find("VPS0001").sender == "A, Ltd"


# AI-assisted (ChatGPT Codex)
def test_exact_summary(capsys):
    assert vps.main(["summary", BOOKINGS]) == 0
    assert capsys.readouterr() == (
        "Valid bookings: 11\nRejected rows: 7\nTotal charge: Rs 2085\n"
        "By service: express=4, fragile=3, standard=4\n", "")


# AI-assisted (ChatGPT Codex)
def test_export(tmp_path, capsys):
    output = tmp_path / "nested" / "report.json"
    assert vps.main(["export", BOOKINGS, str(output)]) == 0
    assert capsys.readouterr() == (f"Wrote {output} (11 parcels)\n", "")
    report = json.loads(output.read_text(encoding="utf-8"))
    assert set(report) == {"valid_count", "total_charge", "rejected", "parcels"}
    assert report["valid_count"] == len(report["parcels"]) == 11
    assert report["total_charge"] == 2085
    assert report["rejected"] == vps.load_bookings(BOOKINGS)[1]
    assert report["parcels"][0] == {
        "parcel_id": "VPS1001", "sender": "Sri Ganesh Stores",
        "destination": "Madurai", "service": "standard", "weight_kg": 2.5, "charge": 100,
    }
    assert [p["parcel_id"] for p in report["parcels"]] == [
        f"VPS{n}" for n in (1001, 1002, 1003, 1005, 1006, 1008, 1011, 1012, 1013, 1014, 1016)
    ]


# AI-assisted (ChatGPT Codex)
@pytest.mark.parametrize("args,code,message", [
    (["route", "Tiruchirappalli", "Madurai"], 0, "Tiruchirappalli -> Dindigul -> Madurai (165 km)"),
    (["route", "Tiruchirappalli", "Rameswaram"], 0, "No route from Tiruchirappalli to Rameswaram"),
    (["route", "Trichy", "Madurai"], 1, "Error: Unknown town: Trichy"),
    (["summary", "missing.csv"], 1, "Error: file not found: missing.csv"),
    (["route", "A", "B", "--roads", "missing.csv"], 1, "Error: file not found: missing.csv"),
])
def test_cli_output(args, code, message, capsys):
    assert vps.main(args) == code
    expected = message + "\n"
    assert capsys.readouterr() == (("", expected) if code else (expected, ""))


# AI-assisted (ChatGPT Codex)
def test_custom_roads(tmp_path, capsys):
    roads = tmp_path / "roads.csv"
    roads.write_text("from,to,km\nA,B,3\nB,C,5\nA,C,10\n", encoding="utf-8")
    assert vps.main(["route", "C", "A", "--roads", str(roads)]) == 0
    assert capsys.readouterr() == ("C -> B -> A (8 km)\n", "")
