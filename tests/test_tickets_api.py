def test_list_returns_seed_tickets(client):
    response = client.get("/api/tickets")
    assert response.status_code == 200
    assert len(response.json()) >= 4


def test_create_and_fetch_ticket(client):
    payload = {
        "customer_id": "cust_900",
        "title": "Printer is not responding",
        "description": "The office printer shows offline since this morning.",
    }
    created = client.post("/api/tickets", json=payload)
    assert created.status_code == 201
    ticket = created.json()
    assert ticket["status"] == "open"
    assert ticket["id"].startswith("tkt_")

    fetched = client.get(f"/api/tickets/{ticket['id']}")
    assert fetched.status_code == 200
    assert fetched.json()["title"] == payload["title"]


def test_unknown_ticket_returns_404(client):
    assert client.get("/api/tickets/tkt_missing").status_code == 404


def test_invalid_payload_returns_422(client):
    response = client.post("/api/tickets", json={"customer_id": "c", "title": "x"})
    assert response.status_code == 422


def test_exact_duplicate_returns_409(client):
    payload = {
        "customer_id": "cust_901",
        "title": "Cannot export the monthly report",
        "description": "The export button does nothing.",
    }
    assert client.post("/api/tickets", json=payload).status_code == 201
    assert client.post("/api/tickets", json=payload).status_code == 409
