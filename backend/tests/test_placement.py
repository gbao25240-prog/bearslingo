from app.services.placement import BANKS
from tests.test_auth import clean, login, signed_in  # noqa: F401

API = "/api/v1/placement"
Q = BANKS["en"]["questions"]


def run(c, correct):
    state = c.post(f"{API}/en/start").json()
    levels = []
    while state["question"]:
        qid = state["question"]["id"]
        assert "why" not in state["question"] and state["result"] is None
        levels.append(Q[qid]["level"])
        body = {"question": qid, "choice": Q[qid]["options"][0 if correct else 1]}
        url = f"{API}/attempts/{state['id']}/answer"
        state = c.post(url, json=body).json()
        assert c.post(url, json=body).status_code == 409
    return state, levels


def test_adaptive_scoring_top_and_bottom():
    for correct, overall, path in ((True, 2, [1, 2, 2]), (False, -1, [1, 0, 0])):
        state, levels = run(signed_in(f"{correct}@example.com"), correct)
        assert levels == path * 4 and state["result"]["overall"] == overall
        assert len({r["prompt"] for r in state["result"]["review"]}) == 12


def test_resume_history_ownership_and_validation():
    a, b = signed_in(), signed_in("b@example.com")
    first = a.post(f"{API}/en/start").json()
    url = f"{API}/attempts/{first['id']}"
    body = {"question": first["question"]["id"], "choice": "không có"}
    assert a.post(f"{url}/answer", json=body).status_code == 422
    assert a.post(f"{url}/answer", json={**body, "correct": True}).status_code == 422
    a.post(f"{API}/../auth/logout")
    assert a.get(url).status_code == 401
    login(a)
    assert a.post(f"{API}/en/start").json() == first
    assert b.get(url).status_code == 404 and b.post(f"{url}/answer", json=body).status_code == 404
    assert b.get(API).json()["history"] == []
    assert len(a.get(API).json()["history"]) == 1
    assert a.post(f"{API}/ja/start").status_code == 404
