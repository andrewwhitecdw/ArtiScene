from step2_describe_object import build_segment_messages


def test_build_segment_messages_text_items_have_no_detail():
    prompt = "test prompt"
    base64_base_image = "base64_base"
    base64_cropped_image = "base64_cropped"
    segment_name = "chair"

    messages = build_segment_messages(
        prompt,
        base64_base_image,
        base64_cropped_image,
        segment_name,
    )

    content = messages[0]["content"]
    text_items = [item for item in content if item["type"] == "text"]
    image_items = [item for item in content if item["type"] == "image_url"]

    assert len(text_items) == 2
    assert len(image_items) == 2

    for item in text_items:
        assert "detail" not in item, "text content items must not contain a 'detail' key"
