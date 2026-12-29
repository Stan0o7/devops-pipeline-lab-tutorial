import app as webapp


def test_index_shows_visit_count(monkeypatch):
    monkeypatch.setattr(webapp, "count_visit", lambda: 42)
    resp = webapp.app.test_client().get("/")
    assert resp.status_code == 200
    assert b"Visits: 42" in resp.data


def test_health_ok_when_db_up(monkeypatch):
    monkeypatch.setattr(webapp, "db_ok", lambda: True)
    resp = webapp.app.test_client().get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok", "db": "ok"}


def test_health_503_when_db_down(monkeypatch):
    monkeypatch.setattr(webapp, "db_ok", lambda: False)
    resp = webapp.app.test_client().get("/health")
    assert resp.status_code == 503
