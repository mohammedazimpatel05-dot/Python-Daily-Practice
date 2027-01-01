def calculate_metrics(numbers):
    return {
        "total": sum(numbers)
    }
  def test_capstone():
    assert calculate_metrics([10, 20])["total"] == 30
    
