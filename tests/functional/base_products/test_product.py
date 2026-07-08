import pytest

from data_to_paper.base_products.product import ValueProduct
from data_to_paper.code_and_output_files.file_view_params import ViewPurpose


def test_value_product_is_valid():
    assert ValueProduct(name="p", value=42).is_valid()
    assert not ValueProduct(name="p").is_valid()


def test_value_product_get_content_as_formatted_text():
    product = ValueProduct(name="p", value="hello")
    assert product._get_content_as_formatted_text(level=1, view_purpose=ViewPurpose.PRODUCT) == "hello"


def test_value_product_as_formatted_text_with_header():
    product = ValueProduct(name="Product", value="content")
    text = product.as_formatted_text(level=1, with_header=True)
    assert text.startswith("# Product\n")
    assert "content" in text


def test_value_product_as_formatted_text_without_header():
    product = ValueProduct(name="Product", value="content")
    text = product.as_formatted_text(level=2, with_header=False)
    assert text == "content"


def test_value_product_as_html():
    product = ValueProduct(name="Product", value="content")
    html = product.as_html(level=1, with_header=True)
    assert "<h1>Product</h1>" in html
    assert "content" in html


def test_value_product_dunder_methods_with_dict_value():
    product = ValueProduct(name="p", value={"a": 1, "b": 2})
    assert product["a"] == 1
    assert "a" in product
    assert len(product) == 2
    assert list(product) == ["a", "b"]
    assert list(product.items()) == [("a", 1), ("b", 2)]
    assert list(product.keys()) == ["a", "b"]
    assert list(product.values()) == [1, 2]

    product["c"] = 3
    assert product["c"] == 3
