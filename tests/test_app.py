import re

from app import app


def test_index():
    r = app.test_client().get("/")
    assert r.status_code == 200


def test_static():
    c = app.test_client()
    page = c.get("/").get_data(as_text=True)
    for path in set(re.findall(r'"(/static/[^"]+)"', page)):
        assert c.get(path).status_code == 200, path
