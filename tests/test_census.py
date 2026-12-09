import json

from szl_carbon_pnl.census import census_tree


def test_census_counts_real_files(tmp_path):
    (tmp_path / "repo-a").mkdir()
    (tmp_path / "repo-a" / "requirements.txt").write_text("flask\n")
    (tmp_path / "repo-a" / "Dockerfile").write_text("FROM python\n")
    (tmp_path / "repo-b").mkdir()
    (tmp_path / "not-a-repo.txt").write_text("x")
    c = census_tree(str(tmp_path))
    assert c["repos_scanned"] == 2
    assert c["repos_with_manifests"] == 1
    assert c["kind_totals"] == {"python": 1, "container": 1}
    by_name = {r["repo"]: r for r in c["repos"]}
    assert set(by_name["repo-a"]["manifests"]) == {"requirements.txt", "Dockerfile"}
    assert by_name["repo-b"]["manifests"] == {}


def test_census_serializable(tmp_path):
    (tmp_path / "r").mkdir()
    json.dumps(census_tree(str(tmp_path)))
