from app.services.skills import SKILLS
from tests.test_auth import clean, login  # noqa: F401
from tests.test_study import API, learner


def first(x):
    return x[0] if isinstance(x, list) else x


def test_all_courses_all_four_skills():
    for i, (key, data) in enumerate(SKILLS.items()):
        language = key[0]
        c = learner(f"s{i}@example.com", *key)
        url = f"{API}/skills/{language}"
        assert "answer" not in c.get(url).json()["reading"][0]["questions"][0]
        for skill in ("listening", "reading"):
            item = data[skill][0]
            good = [first(q["answer"]) for q in item["questions"]]
            assert c.post(f"{url}/{skill}/{item['id']}", json={"answers": good}).json()["score"] == 2
            assert c.post(f"{url}/{skill}/{item['id']}", json={"answers": []}).status_code == 422
        assert c.post(f"{url}/speaking", json={"item": data["listening"][0]["id"], "rating": 3}).status_code == 200
        assert c.post(f"{url}/speaking", json={"item": "x", "rating": 3}).status_code == 404
        assert c.post(f"{url}/writing/sentence", json={"text": "a"}).json()["score"] == 0
        assert len(c.get(f"{API}/skills/progress").json()) == 4


def test_drafts_persist_and_stay_private():
    a, b = learner(), learner("b@example.com")
    url = f"{API}/skills/en"
    assert a.put(f"{url}/writing/sentence/draft", json={"text": "My mother"}).status_code == 200
    a.post(f"{url}/writing/sentence", json={"text": "My mother is kind."})
    a.post(f"{API}/auth/logout")
    assert a.get(url).status_code == 401
    login(a)
    assert a.get(url).json()["writing"][0]["draft"] == "My mother"
    assert a.get(f"{API}/skills/progress").json()[0]["average"] == 100
    assert b.get(url).json()["writing"][0]["draft"] == ""
    assert b.get(f"{API}/skills/progress").json() == []
