def calculate_metrics(numbers):
    return {
        "total": sum(numbers),
        "count": len(numbers),
    }


def test_capstone():
    assert calculate_metrics([10, 20])["total"] == 30
  output pytest
