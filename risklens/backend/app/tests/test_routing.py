from app.modules.routing.service import CATEGORY_DEPARTMENT_MAP


def test_accident_routes_to_traffic_police():
    assert CATEGORY_DEPARTMENT_MAP["accident"] == "traffic_police"


def test_pothole_routes_to_nmc():
    assert CATEGORY_DEPARTMENT_MAP["road_damage"] == "nmc"
