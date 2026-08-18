from dam_experiment.html_rendering import render_html_document


def test_render_html_document_preserves_declared_node_order_and_roles():
    model = {
        "nodes": [
            {"id": "page", "parent": None, "tag": "main", "class": "page"},
            {"id": "card", "parent": "page", "tag": "article", "class": "card", "semantic_role": "content-card"},
            {"id": "image", "parent": "card", "asset": "beer.jpg", "alt": "Beer", "semantic_role": "primary-visual", "style": {"width": "100%"}},
            {"id": "title", "parent": "card", "content": "Craft Beer Night", "semantic_role": "headline"},
            {"id": "meta", "parent": "card", "content": "2026.08.29 / Chiba", "semantic_role": "metadata"},
        ],
        "structs": [{"id": "card-struct", "kind": "struct", "members": ["image", "title", "meta"]}],
    }
    html = render_html_document(model, title="Example")
    assert '<article data-dam-id="card" data-role="content-card" class="card">' in html
    assert 'data-role="primary-visual"' in html
    assert '<h2 data-dam-id="title" data-role="headline">Craft Beer Night</h2>' in html
    assert html.index('data-dam-id="image"') < html.index('data-dam-id="title"') < html.index('data-dam-id="meta"')


def test_render_html_document_escapes_content_and_attributes():
    model = {
        "nodes": [
            {"id": "root", "parent": None, "content": "<script>alert(1)</script>", "class": 'x"y'},
        ]
    }
    html = render_html_document(model)
    assert "<script>alert(1)</script>" not in html
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in html
    assert 'class="x&quot;y"' in html
