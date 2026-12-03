from urllib.parse import urlparse

import pytest
from playwright.sync_api import Page, Route, expect

BASE_URL = "http://localhost:4200"

USER = {
    "username": "testuser",
    "email": "test@example.com",
    "token": "test-token",
    "bio": "",
    "image": "",
}


@pytest.mark.parametrize("attempt", [1, 2, 3])
@pytest.mark.parametrize(
    "success",
    [
        pytest.param(True, id="TC01-success"),
        pytest.param(False, id="TC02-failure"),
    ],
)
def test_article_publication(page: Page, success: bool, attempt: int) -> None:

    article = {
        "slug": f"test-article-{attempt}",
        "title": f"Test Article {attempt}",
        "description": "Test description",
        "body": "Test article content",
        "tagList": ["test"],
        "createdAt": "2026-12-03T10:00:00Z",
        "updatedAt": "2026-12-03T10:00:00Z",
        "favorited": False,
        "favoritesCount": 0,
        "author": {
            "username": USER["username"],
            "bio": "",
            "image": "",
            "following": False,
        },
    }

    def mock_api(route: Route) -> None:
        path = urlparse(route.request.url).path
        method = route.request.method

        if path == "/api/user" and method == "GET":
            route.fulfill(json={"user": USER})

        elif path == "/api/articles" and method == "POST":
            if success:
                route.fulfill(
                    status=201,
                    json={"article": article},
                )
            else:
                route.fulfill(
                    status=422,
                    json={"errors": {"title": ["Publication rejected"]}},
                )

        elif path == f"/api/articles/{article['slug']}":
            route.fulfill(json={"article": article})

        elif path == f"/api/articles/{article['slug']}/comments":
            route.fulfill(json={"comments": []})

        else:
            route.fulfill(status=404, json={})

    page.route("**/api/**", mock_api)

    page.add_init_script("localStorage.setItem('jwtToken', 'test-token');")

    page.goto(f"{BASE_URL}/editor")

    page.get_by_placeholder("Article Title").fill(article["title"])
    page.get_by_placeholder("What's this article about?").fill(article["description"])
    page.get_by_placeholder("Write your article (in markdown)").fill(article["body"])

    page.get_by_placeholder("Enter tags").fill("test")

    message = page.get_by_text("Article published", exact=True)

    expect(message).to_have_count(0)

    page.get_by_role("button", name="Publish Article").click()

    if success:
        expect(page).to_have_url(f"{BASE_URL}/article/{article['slug']}")

        expect(page.get_by_role("heading", name=article["title"])).to_be_visible()

        expect(message).to_be_visible(timeout=1000)

    else:
        expect(page.get_by_text("title Publication rejected", exact=True)).to_be_visible()

        expect(page).to_have_url(f"{BASE_URL}/editor")
        expect(message).to_have_count(0)
