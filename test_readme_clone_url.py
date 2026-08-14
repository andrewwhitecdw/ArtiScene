import pathlib
import re


def test_readme_uses_public_clone_url():
    readme = pathlib.Path("README.md").read_text()
    urls = re.findall(r"git clone\s+(\S+)", readme)
    assert urls, "No `git clone` URL found in README"
    assert all("gitlab-master.nvidia.com" not in u for u in urls), (
        f"README contains internal NVIDIA clone URL: {urls}"
    )
    assert all(u.startswith("https://github.com/") for u in urls), (
