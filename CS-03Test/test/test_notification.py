import pytest
from src.notification import check_notification

@pytest.mark.parametrize("status, response_time, expected", [
    ("accepted", 1, True), # BB-01
    ("accepted", 6.5, True), # BB-02
    ("rejected", 12, True), # BB-03
    ("accepted", 13, False), # BB-04
    ("rejected", 14, False), # BB-05
])

def test_check_notification(status, response_time, expected):
    assert check_notification(status, response_time) == expected