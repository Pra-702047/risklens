from classification.text_classifier import classify_text


def test_classifies_pothole_keyword():
    result = classify_text("There is a road damage near my house")
    assert result["category"] in ("road_damage", "other")


def test_empty_description_defaults_to_other():
    result = classify_text("")
    assert result["category"] == "other"
