from duplicate_detection.similarity import haversine_meters, is_within_geo_time_window


def test_haversine_zero_distance():
    assert haversine_meters(21.1458, 79.0882, 21.1458, 79.0882) == 0


def test_within_geo_window_true_for_nearby_points():
    a = {"lat": 21.1458, "lng": 79.0882}
    b = {"lat": 21.1459, "lng": 79.0883}
    assert is_within_geo_time_window(a, b) is True
